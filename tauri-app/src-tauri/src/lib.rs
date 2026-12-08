use std::process::{Child, Command};
use std::sync::Mutex;
use tauri::{Manager, RunEvent};

#[cfg(target_os = "windows")]
use std::os::windows::process::CommandExt;

struct PythonEngine(Mutex<Option<Child>>);

fn spawn_python_engine() -> Option<Child> {
    if let Ok(exe) = std::env::current_exe() {
        if let Some(exe_dir) = exe.parent() {
            let bundled_engine = exe_dir.join("kconverts-engine.exe");
            if bundled_engine.exists() {
                let mut cmd = Command::new(&bundled_engine);
                #[cfg(target_os = "windows")]
                cmd.creation_flags(0x08000000); // CREATE_NO_WINDOW
                return cmd.spawn().ok();
            }
        }

        let mut dir = exe.parent();
        while let Some(d) = dir {
            let candidate = d.join("src").join("api").join("server.py");
            if candidate.exists() {
                let mut cmd = Command::new("python");
                cmd.arg(&candidate);
                #[cfg(target_os = "windows")]
                cmd.creation_flags(0x08000000); // CREATE_NO_WINDOW
                return cmd.spawn().ok();
            }
            dir = d.parent();
        }
    }

    let mut cmd = Command::new("python");
    cmd.arg("src/api/server.py");
    #[cfg(target_os = "windows")]
    cmd.creation_flags(0x08000000); // CREATE_NO_WINDOW

    cmd.spawn().ok()
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    let child = spawn_python_engine();

    let app = tauri::Builder::default()
        .plugin(tauri_plugin_dialog::init())
        .manage(PythonEngine(Mutex::new(child)))
        .setup(|app| {
            if cfg!(debug_assertions) {
                app.handle().plugin(
                    tauri_plugin_log::Builder::default()
                        .level(log::LevelFilter::Info)
                        .build(),
                )?;
            }
            Ok(())
        })
        .build(tauri::generate_context!())
        .expect("error while building tauri application");

    app.run(|app_handle, event| {
        if let RunEvent::Exit = event {
            if let Some(state) = app_handle.try_state::<PythonEngine>() {
                if let Ok(mut guard) = state.0.lock() {
                    if let Some(mut proc) = guard.take() {
                        let _ = proc.kill();
                    }
                }
            }
        }
    });
}
