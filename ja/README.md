# Japanese

- Original model: [datmt24/pocket-voices](https://huggingface.co/datmt24/pocket-voices/tree/b42bb3d1bd2a88185d1d06e3476966f345a56619)
- License: Apache-2.0, see [LICENSE](LICENSE)
- Pocket Voices Japanese (TinyVoca) by datmt, file `onnx/ja/model_fp16.onnx`
- Trained on synthetic speech of [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) by OpenBMB (Apache-2.0); text sources and their licenses: [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md)
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

The inputs `tone_ids` and `syl_pos` are packed into `stress` (place in the syllable + 4 * tone) and unpacked inside the graph; `pause` is 1 and the stress features of foreign words are neutral (1, 0, 0), both fixed in the graph. `pitch_range` has no effect. The weights are the same.

## Voices

0. [man](samples/man.wav)
1. [woman](samples/woman.wav)

The voices are synthetic. Tell your listeners so, and do not use them to impersonate a person, for fraud or for disinformation.
