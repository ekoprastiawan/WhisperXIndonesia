import os
import time
    
def diarization_progress(
    percent,
    progress_callback=None,
    log_callback=None
):

    if progress_callback:

        value = 80 + (
            percent * 0.15
        )

        if value > 95:
            value = 95

        progress_callback(value)

    if log_callback:

        log_callback(
            f"Diarization {percent:.0f}%"
        )

from datetime import timedelta


def format_time(seconds):

    return str(
        timedelta(
            seconds=int(seconds)
        )
    )
    
def transcribe(
    audio_file,
    output_file,
    model_size,
    hf_token,
    speaker_option,
    diarization_enabled,
    log_callback=None,
    progress_callback=None
):
    try:
        import torch
        import transformers
        from transformers.pipelines.base import Pipeline

        # WhisperX imports `Pipeline` from transformers top-level.
        # In trimmed PyInstaller builds that symbol may not be eagerly
        # exposed even though the base implementation exists.
        if not hasattr(
            transformers,
            "Pipeline"
        ):
            transformers.Pipeline = Pipeline

        import whisperx

        DEVICE = (
            "cuda"
            if torch.cuda.is_available()
            else "cpu"
        )
        
        if log_callback:

            log_callback(
                f"Device: {DEVICE}"
            )

            if DEVICE == "cpu":

                log_callback(
                    "GPU NVIDIA tidak terdeteksi, menggunakan CPU."
                )
                
        os.makedirs(
            "output",
            exist_ok=True
        )

        if log_callback:
            log_callback("[1/4] Loading model...")

        start = time.time()

        compute_type = (
            "float16"
            if DEVICE == "cuda"
            else "int8"
        )
        
        if log_callback:

            log_callback(
                f"Compute Type: {compute_type}"
            )

        model = whisperx.load_model(
            model_size,
            device=DEVICE,
            compute_type=compute_type,
            language="id"
        )

        if log_callback:
            log_callback(
                f"Model loaded ({time.time()-start:.1f} detik)"
            )

        if progress_callback:
            progress_callback(20)

        if log_callback:
            log_callback("[2/4] Loading audio...")

        audio = whisperx.load_audio(
            audio_file
        )

        if progress_callback:
            progress_callback(40)

        if log_callback:
            log_callback("[3/4] Transcribing...")

        start = time.time()

        result = model.transcribe(
            audio
        )

        if log_callback:
            log_callback(
                f"Transkripsi selesai ({time.time()-start:.1f} detik)"
            )

        if progress_callback:
            progress_callback(60)

        # ==========================================
        # DIARIZATION
        # ==========================================

        if diarization_enabled:

            if log_callback:
                log_callback(
                    "Memuat modul diarization..."
                )

            from whisperx.diarize import (
                DiarizationPipeline
            )

            if log_callback:
                log_callback(
                    "[4/5] Speaker diarization..."
                )

            diarize_model = DiarizationPipeline(
                token=hf_token,
                device=DEVICE
            )

            if speaker_option == "Auto":

                diarize_segments = diarize_model(
                    audio_file,
                    progress_callback=lambda p:
                        diarization_progress(
                            p,
                            progress_callback,
                            log_callback
                        )
                )

            else:

                diarize_segments = diarize_model(
                    audio_file,
                    min_speakers=2,
                    max_speakers=int(
                        speaker_option
                    ),
                    progress_callback=lambda p:
                        diarization_progress(
                            p,
                            progress_callback,
                            log_callback
                        )
                )

            if log_callback:
                log_callback(
                    "Assigning speakers..."
                )

            result = whisperx.assign_word_speakers(
                diarize_segments,
                result
            )

        else:

            if progress_callback:
                progress_callback(95)

        # ==========================================
        # SAVE FILE
        # ==========================================

        if log_callback:
            log_callback("[5/5] Saving file...")

        from datetime import datetime

        base_name = os.path.splitext(
            os.path.basename(audio_file)
        )[0]

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        output_filename = (
            f"{base_name}_{timestamp}.txt"
        )

        output_path = os.path.join(
            "output",
            output_filename
        )

        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(
                f"NAMA FILE        : "
                f"{os.path.basename(audio_file)}\n"
            )

            f.write(
                f"NAMA MODEL       : "
                f"{model_size}\n"
            )

            f.write(
                f"WAKTU PEMBUATAN  : "
                f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            )

            f.write(
                f"DIARIZATION      : "
                f"{'Ya' if diarization_enabled else 'Tidak'}\n"
            )

            f.write(
                f"JMl. PEMBICARA   : "
                f"{speaker_option}\n"
            )

            f.write(
                "\n"
                + "=" * 60
                + "\n\n"
            )
            
            speaker_map = {}
            speaker_counter = 1

            merged_blocks = []

            current_speaker = None
            current_text = []
            current_start = None
            current_end = None

            MERGE_GAP_SECONDS = 10

            for segment in result["segments"]:

                speaker = segment.get(
                    "speaker",
                    "UNKNOWN"
                )

                if speaker not in speaker_map:

                    speaker_map[speaker] = (
                        f"Pembicara {speaker_counter}"
                    )

                    speaker_counter += 1

                speaker = speaker_map[speaker]

                text = segment["text"].strip()

                start_sec = float(
                    segment["start"]
                )

                end_sec = float(
                    segment["end"]
                )

                if current_speaker is None:

                    current_speaker = speaker
                    current_text = [text]
                    current_start = start_sec
                    current_end = end_sec

                    continue

                same_speaker = (
                    speaker == current_speaker
                )

                short_gap = (
                    start_sec - current_end
                ) <= MERGE_GAP_SECONDS

                if same_speaker and short_gap:

                    current_text.append(text)
                    current_end = end_sec

                else:

                    merged_blocks.append({
                        "speaker": current_speaker,
                        "start": current_start,
                        "end": current_end,
                        "text": " ".join(
                            current_text
                        )
                    })

                    current_speaker = speaker
                    current_text = [text]
                    current_start = start_sec
                    current_end = end_sec

            if current_text:

                merged_blocks.append({
                    "speaker": current_speaker,
                    "start": current_start,
                    "end": current_end,
                    "text": " ".join(
                        current_text
                    )
                })

            for block in merged_blocks:

                start_txt = format_time(
                    block["start"]
                )

                end_txt = format_time(
                    block["end"]
                )

                f.write(
                    f"[{block['speaker']}] "
                    f"({start_txt} - {end_txt})\n"
                )

                f.write(
                    block["text"]
                )

                f.write("\n\n")
                
        if progress_callback:
            progress_callback(100)

        if log_callback:
            log_callback(
                f"Hasil disimpan: {output_filename}"
            )

        return True

    except Exception as e:

        if log_callback:
            log_callback(
                f"ERROR: {str(e)}"
            )

        raise
