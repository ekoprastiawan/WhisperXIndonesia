import threading
import os
import json
import ttkbootstrap as tb
import webbrowser

from tkinter import filedialog, messagebox

app = tb.Window(themename="litera")

app.title("WhisperX Indonesia")
app.geometry("800x900")
app.minsize(800, 900)
app.resizable(
    True,
    True
)

CONFIG_FILE = "config.json"

frame = tb.Frame(app, padding=20)
frame.pack(fill="both", expand=True)

def load_config():

    if not os.path.exists(
        CONFIG_FILE
    ):
        return {}

    try:

        with open(
            CONFIG_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    except:

        return {}

def save_config(data):

    with open(
        CONFIG_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            ensure_ascii=False,
            indent=4
        )
        
tb.Label(
    frame,
    text="WhisperX Indonesia",
    font=("Segoe UI", 16)
).pack(pady=10)

config = load_config()

audio_var = tb.StringVar()

tb.Label(
    frame,
    text="File Audio"
).pack(anchor="w")

audio_frame = tb.Frame(frame)
audio_frame.pack(fill="x", pady=5)

tb.Entry(
    audio_frame,
    textvariable=audio_var
).pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 10)
)

def browse_audio():
    filename = filedialog.askopenfilename(
        filetypes=[
            (
                "Audio Files",
                "*.mp3 *.wav *.m4a *.mp4"
            )
        ]
    )

    if filename:

        audio_var.set(filename)

        basename = os.path.splitext(
            os.path.basename(filename)
        )[0]

        output_var.set(
            basename + ".txt"
        )

tb.Button(
    audio_frame,
    text="Browse",
    command=browse_audio,
    bootstyle="primary"
).pack(side="right")

tb.Label(
    frame,
    text="Model"
).pack(
    anchor="w",
    pady=(15, 0)
)

model_var = tb.StringVar(
    value=config.get(
        "model",
        "medium"
    )
)

tb.Combobox(
    frame,
    textvariable=model_var,
    values=[
        "medium",
        "large-v3"
    ],
    state="readonly"
).pack(
    fill="x",
    pady=5
)

token_var = tb.StringVar(
    value=config.get(
        "hf_token",
        ""
    )
)

token_container = tb.Frame(frame)

tb.Label(
    token_container,
    text="HuggingFace Token"
).pack(
    anchor="w",
    pady=(8, 0)
)

token_frame = tb.Frame(token_container)

token_frame.pack(
    fill="x",
    pady=5
)

tb.Entry(
    token_frame,
    textvariable=token_var,
    show="*"
).pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 10)
)

tb.Button(
    token_frame,
    text="Daftar",
    bootstyle="info",
    command=lambda: webbrowser.open(
        "https://huggingface.co/join"
    )
).pack(
    side="left",
    padx=(0, 5)
)

tb.Button(
    token_frame,
    text="Token",
    bootstyle="secondary",
    command=lambda: webbrowser.open(
        "https://huggingface.co/settings/tokens"
    )
).pack(
    side="left"
)

remember_token_var = tb.BooleanVar(
    value=True
)

tb.Checkbutton(
    token_container,
    text="Simpan token",
    variable=remember_token_var,
    bootstyle="success"
).pack(
    anchor="w"
)

speaker_var = tb.StringVar(
    value=config.get(
        "speaker",
        "Auto"
    )
)

speaker_container = tb.Frame(frame)

tb.Label(
    speaker_container,
    text="Jumlah Pembicara"
).pack(
    anchor="w",
    pady=(15, 0)
)

tb.Combobox(
    speaker_container,
    textvariable=speaker_var,
    values=[
        "Auto",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "10"
    ],
    state="readonly"
).pack(
    fill="x",
    pady=5
)

diarization_var = tb.BooleanVar(
    value=config.get(
        "diarization",
        False
    )
)

tb.Checkbutton(
    frame,
    text="Identifikasi Pembicara (Diarization)",
    variable=diarization_var,
    bootstyle="success"
).pack(
    anchor="w",
    pady=(10, 0)
)

def toggle_diarization():

    if diarization_var.get():

        if not speaker_container.winfo_ismapped():

            speaker_container.pack(
                fill="x",
                before=output_label
            )

        if not token_container.winfo_ismapped():

            token_container.pack(
                fill="x",
                before=output_label
            )

    else:

        speaker_container.pack_forget()

        token_container.pack_forget()

output_label = tb.Label(
    frame,
    text="Output File"
)

output_label.pack(
    anchor="w",
    pady=(15, 0)
)

output_var = tb.StringVar(
    value="hasil_diarization.txt"
)

output_frame = tb.Frame(frame)
output_frame.pack(
    fill="x",
    pady=5
)

tb.Entry(
    output_frame,
    textvariable=output_var
).pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 10)
)

def run_transcription():

    try:
        from transcriber import transcribe

        transcribe(
            audio_file=audio_var.get(),
            output_file=output_var.get(),
            model_size=model_var.get(),
            hf_token=token_var.get(),
            speaker_option=speaker_var.get(),
            diarization_enabled=diarization_var.get(),
            log_callback=write_log,
            progress_callback=set_progress
        )

        write_log("Selesai")

    except Exception as e:

        app.after(
            0,
            messagebox.showerror,
            "Transkripsi Gagal",
            str(e)
        )

    finally:

        app.after(
            0,
            start_button.config,
            {"state": "normal"}
        )


def start_transcription():

    if not audio_var.get():

        messagebox.showerror(
            "Error",
            "Pilih file audio terlebih dahulu."
        )

        return

    if (
        diarization_var.get()
        and
        not token_var.get().strip()
    ):

        messagebox.showerror(
            "Token Dibutuhkan",
            (
                "Speaker diarization "
                "memerlukan HuggingFace Token."
            )
        )

        return    
        
    if remember_token_var.get():

        save_config({
            "hf_token": token_var.get(),
            "diarization": diarization_var.get(),
            "model": model_var.get(),
            "speaker": speaker_var.get()
        })
        
    write_log("")
    write_log("=" * 50)
    write_log("Memulai proses...")

    set_progress(0)

    start_button.config(
        state="disabled"
    )

    thread = threading.Thread(
        target=run_transcription,
        daemon=True
    )

    thread.start()
    
progress_var = tb.DoubleVar(value=0)

start_button = tb.Button(
    frame,
    text="START",
    command=start_transcription,
    bootstyle="success"
)

start_button.pack(
    fill="x",
    pady=(10, 10)
)

tb.Button(
    frame,
    text="Buka Folder Output",
    bootstyle="secondary",
    command=lambda: os.startfile(
        os.path.abspath("output")
    )
).pack(
    fill="x",
    pady=(0, 10)
)

progress_bar = tb.Progressbar(
    frame,
    variable=progress_var,
    maximum=100,
    bootstyle="success"
)

progress_bar.pack(
    fill="x",
    pady=(0, 10)
)

tb.Label(
    frame,
    text="Status"
).pack(
    anchor="w",
    pady=(20, 0)
)

log_frame = tb.Frame(frame)
log_frame.pack(
    fill="both",
    expand=True,
    pady=5
)

scrollbar = tb.Scrollbar(
    log_frame,
    orient="vertical"
)

scrollbar.pack(
    side="right",
    fill="y"
)

log_text = tb.Text(
    log_frame,
    height=8,
    yscrollcommand=scrollbar.set
)

log_text.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.config(
    command=log_text.yview
)

log_text.insert(
    "end",
    "WhisperX GUI siap digunakan...\n"
)

log_text.configure(
    state="disabled"
)

def _append_log(message):

    log_text.configure(
        state="normal"
    )

    log_text.insert(
        "end",
        message + "\n"
    )

    log_text.see("end")

    log_text.configure(
        state="disabled"
    )

def write_log(message):

    if threading.current_thread() is threading.main_thread():

        _append_log(message)

    else:

        app.after(
            0,
            _append_log,
            message
        )

def _set_progress_ui(value):

    progress_var.set(value)

    app.update_idletasks()
    
def set_progress(value):

    if threading.current_thread() is threading.main_thread():

        _set_progress_ui(value)

    else:

        app.after(
            0,
            _set_progress_ui,
            value
        )
    
write_log("GUI berhasil dimuat")
write_log("Menunggu input pengguna")

toggle_diarization()

diarization_var.trace_add(
    "write",
    lambda *args: toggle_diarization()
)

app.mainloop()
