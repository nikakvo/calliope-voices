# Calliope voices

Text-to-speech models for [Calliope](https://github.com/nikakvo/Calliope), an offline speech engine for Android. Their makers publish most of them, or a part of them, only as PyTorch checkpoints; here all are ONNX files, which run on a phone. The app downloads them from its voice catalog.

The voices were made and trained by the people named below, not by this project. Every folder has the license, the credits and the list of changes.

| Language | Voices | License | Original |
|---|---|---|---|
| [Arabic](ar/) | 8 | Apache-2.0 | [oddadmix/tiny-voca-arabic-v2.1](https://huggingface.co/oddadmix/tiny-voca-arabic-v2.1) |
| [Danish](da/) | 1 | Apache-2.0 | [gowombat/tiny-voca-da](https://huggingface.co/gowombat/tiny-voca-da) |
| [German](de/) | 12 | CC-BY-4.0 | [SebastianBodza/Kartoffel-TinyVoca-Nano](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano) |
| [Greek](el/) | 2 | CC-BY-4.0 | [ComputationalLinguisticsPlatform/tiny-voca-gr](https://huggingface.co/ComputationalLinguisticsPlatform/tiny-voca-gr) |
| [Persian](fa/) | 2 | Apache-2.0 | [oddadmix/tiny-voca-persian](https://huggingface.co/oddadmix/tiny-voca-persian) |
| [Finnish](fi/) | 2 | Apache-2.0 | [Zokker1/tiny-voca-fi-v4](https://github.com/Zokker1/tiny-voca-fi-v4) |
| [Hebrew](he/) | 1 | CC-BY-4.0 | [thewh1teagle/piper-he-noa](https://huggingface.co/thewh1teagle/piper-he-noa) |
| [Hindi](hi/) | 8 | CC-BY-4.0 | [RL10x/tiny-voca-hindi](https://huggingface.co/RL10x/tiny-voca-hindi) |
| [Indonesian](id/) | 4 | Apache-2.0 | [kudaliar/tiny-voca-id](https://huggingface.co/kudaliar/tiny-voca-id) |
| [Italian](it/) | 14 | Apache-2.0 | [carbogninalberto/tiny-voca-it](https://github.com/carbogninalberto/tiny-voca-it) |
| [Vietnamese](vi/) | 2 | Apache-2.0 | [datmt24/pocket-voices](https://huggingface.co/datmt24/pocket-voices) |
| [Japanese](ja/) | 2 | Apache-2.0 | [datmt24/pocket-voices](https://huggingface.co/datmt24/pocket-voices) |
| [Korean](ko/) | 2 | Apache-2.0 | [datmt24/pocket-voices](https://huggingface.co/datmt24/pocket-voices) |
| [Swahili](sw/) | 7 | CC-BY-SA-4.0 | [adoamesh/tiny-voca-swahili](https://huggingface.co/adoamesh/tiny-voca-swahili) |
| [Malayalam](ml/) | 6 | CC-BY-SA-4.0 | [Aslamsdm/malayalam-tiny-voca](https://huggingface.co/Aslamsdm/malayalam-tiny-voca) |
| [Polish](pl/) | 1 | OpenMDW-1.1 | [cpral/MikolAI-Tyci-Tyci-4.53M-0.3-Polish-PL-TTS](https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.3-Polish-PL-TTS) |
| [Telugu](te/) | 6 | Apache-2.0 | [JaiJaya/telugu-tiny-voca](https://huggingface.co/JaiJaya/telugu-tiny-voca) |
| [Urdu](ur/) | 2 | Apache-2.0 | [oddadmix/tiny-voca-urdu](https://huggingface.co/oddadmix/tiny-voca-urdu) |
| [Uzbek](uz/) | 1 | Apache-2.0 | [Inomjonov/tiny-voca-uzbek-navoiy](https://huggingface.co/Inomjonov/tiny-voca-uzbek-navoiy) |
| [Bengali, Gujarati, Kannada, Manipuri, Marathi, Odia, Punjabi, Sanskrit, Sindhi, Tamil](indic/) | 8 each | CC-BY-4.0 | [RL10x/tiny-voca-indic-30m](https://huggingface.co/RL10x/tiny-voca-indic-30m) |

## Format

Inputs: `tokens` and `stress` (int64, 1 x N), `voice` (int64), `speed`, `pitch_shift`, `pitch_range` (float32). Outputs: `audio` (24 kHz) and `durations` (frames of 256 samples per token). `model.json` lists the symbols in the order of their ids. A model needs the text rules it was trained with; those are part of Calliope.
