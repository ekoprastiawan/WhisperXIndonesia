# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.utils.hooks import collect_data_files, collect_submodules, copy_metadata


datas = [
    ("assets/README.txt", "assets"),
]

for dist_name in [
    "whisperx",
    "faster-whisper",
    "ctranslate2",
    "torch",
    "torchaudio",
    "torchcodec",
    "transformers",
    "tokenizers",
    "huggingface-hub",
    "safetensors",
    "pyannote.audio",
    "pyannote.core",
    "pyannote.database",
    "pyannote.metrics",
    "pyannote.pipeline",
]:
    try:
        datas += copy_metadata(dist_name)
    except Exception:
        pass

for pkg_name in [
    "whisperx",
    "pyannote.audio",
    "pyannote.core",
    "pyannote.database",
    "pyannote.metrics",
    "pyannote.pipeline",
]:
    try:
        datas += collect_data_files(pkg_name)
    except Exception:
        pass


# Keep WhisperX itself complete, but stop the old "collect everything" approach
# that pulled in whole ecosystems from pyannote/transformers.
hiddenimports = collect_submodules("whisperx")

hiddenimports += [
    "transformers.pipelines.base",
    "transformers.pipelines.pt_utils",
    "transformers.models.auto",
    "transformers.models.wav2vec2",
    "transformers.models.wav2vec2.configuration_wav2vec2",
    "transformers.models.wav2vec2.feature_extraction_wav2vec2",
    "transformers.models.wav2vec2.modeling_wav2vec2",
    "transformers.models.wav2vec2.processing_wav2vec2",
    "transformers.models.wav2vec2.tokenization_wav2vec2",
    "pyannote.audio.core",
    "pyannote.audio.core.inference",
    "pyannote.audio.core.io",
    "pyannote.audio.core.model",
    "pyannote.audio.core.pipeline",
    "pyannote.audio.models.embedding",
    "pyannote.audio.models.embedding.xvector",
    "pyannote.audio.models.segmentation",
    "pyannote.audio.models.segmentation.PyanNet",
    "pyannote.audio.models.segmentation.SSeRiouSS",
    "pyannote.audio.pipelines",
    "pyannote.audio.pipelines.clustering",
    "pyannote.audio.pipelines.speaker_diarization",
    "pyannote.audio.pipelines.utils",
    "pyannote.audio.pipelines.utils.diarization",
    "pyannote.audio.pipelines.utils.getter",
    "pyannote.audio.pipelines.utils.hook",
    "pyannote.audio.pipelines.voice_activity_detection",
    "pyannote.audio.tasks.segmentation",
    "pyannote.audio.tasks.segmentation.speaker_diarization",
    "pyannote.audio.tasks.segmentation.voice_activity_detection",
    "pyannote.audio.telemetry",
    "pyannote.audio.telemetry.metrics",
    "pyannote.pipeline",
    "pyannote.pipeline.blocks",
    "pyannote.pipeline.parameter",
]


excludes = [
    "IPython",
    "jupyter",
    "notebook",
    "pytest",
    "test",
    "tkinter.test",
    "torch.utils.benchmark",
    "transformers.commands",
    "transformers.models.aimv2",
    "transformers.models.albert",
    "transformers.models.align",
    "transformers.models.altclip",
    "transformers.models.apertus",
    "transformers.models.arcee",
    "transformers.models.aria",
    "transformers.models.audio_spectrogram_transformer",
    "transformers.models.autoformer",
    "transformers.models.aya_vision",
    "transformers.models.bamba",
    "transformers.models.bark",
    "transformers.models.bart",
    "transformers.models.beit",
    "transformers.models.big_bird",
    "transformers.models.blenderbot",
    "transformers.models.blip",
    "transformers.models.bloom",
    "transformers.models.camembert",
    "transformers.models.chameleon",
    "transformers.models.chinese_clip",
    "transformers.models.clip",
    "transformers.models.clvp",
    "transformers.models.codegen",
    "transformers.models.convnext",
    "transformers.models.deberta",
    "transformers.models.deit",
    "transformers.models.detr",
    "transformers.models.dinat",
    "transformers.models.donut",
    "transformers.models.electra",
    "transformers.models.falcon",
    "transformers.models.florence2",
    "transformers.models.gemma",
    "transformers.models.gpt2",
    "transformers.models.gptj",
    "transformers.models.ijepa",
    "transformers.models.layoutlm",
    "transformers.models.llama",
    "transformers.models.llava",
    "transformers.models.longformer",
    "transformers.models.maskformer",
    "transformers.models.mbart",
    "transformers.models.mistral",
    "transformers.models.mobilebert",
    "transformers.models.mt5",
    "transformers.models.nllb",
    "transformers.models.opt",
    "transformers.models.owlvit",
    "transformers.models.pegasus",
    "transformers.models.perceiver",
    "transformers.models.phi",
    "transformers.models.pix2struct",
    "transformers.models.qwen2",
    "transformers.models.regnet",
    "transformers.models.resnet",
    "transformers.models.roberta",
    "transformers.models.sam",
    "transformers.models.seamless_m4t",
    "transformers.models.segformer",
    "transformers.models.siglip",
    "transformers.models.speech_to_text",
    "transformers.models.swin",
    "transformers.models.t5",
    "transformers.models.time_series_transformer",
    "transformers.models.tvlt",
    "transformers.models.vilt",
    "transformers.models.vision_encoder_decoder",
    "transformers.models.vision_text_dual_encoder",
    "transformers.models.vit",
    "transformers.models.vit_mae",
    "transformers.models.whisper",
    "transformers.models.xclip",
    "transformers.models.xglm",
    "transformers.models.xlm",
    "transformers.models.xlnet",
    "pyannote.audio.utils.preview",
    "pyannote.core.notebook",
    "pyannote.metrics.plot",
]


a = Analysis(
    ["gui.py"],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=excludes,
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="WhisperXIndonesia",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="WhisperXIndonesia",
)
