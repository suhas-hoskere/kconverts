use std::process::{Child, Command};
use std::sync::Mutex;
use tauri::{Manager, RunEvent};

#[cfg(target_os = "windows")]
use std::os::windows::process::CommandExt;

struct PythonEngine(Mutex<Option<Child>>);

fn spawn_python_engine() -> Option<Child> {
    let mut script_path: Option<std::path::PathBuf> = None;

    if let Ok(exe) = std::env::current_exe() {
        let mut dir = exe.parent();
        while let Some(d) = dir {
            let candidate = d.join("src").join("api").join("server.py");
            if candidate.exists() {
                script_path = Some(candidate);
                break;
            }
            dir = d.parent();
        }
    }

    let script = script_path.unwrap_or_else(|| std::path::PathBuf::from("src/api/server.py"));

    let mut cmd = Command::new("python");
    cmd.arg(&script);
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
