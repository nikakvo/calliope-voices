# Finnish

- Original model: [Zokker1/tiny-voca-fi-v4](https://github.com/Zokker1/tiny-voca-fi-v4/tree/2bbd33cb978bf9345ba3bed3ab51ee579323735b)
- License: Apache-2.0, see [LICENSE](LICENSE)
- tiny-voca-fi-v4 by Zokker1, file `joint_inference.pt` of the release v4
- Training speech: CSS10 Finnish (man) and VoxPopuli Finnish (woman), both CC0-1.0
- Vocoder fine-tuned from [vocos-mel-24khz](https://huggingface.co/charactr/vocos-mel-24khz) by Charactr (MIT)
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

Exported from the PyTorch checkpoint to ONNX; the weights are the same. The acoustic model, the bridge and the Vocos vocoder are one graph, the weights are stored in 16 bits. The effects of the maker's script (changed lengths and pitch of some words, pitch wobble, equalizer, echo) are not included. `pitch_shift` has no effect.

## Voices

0. [woman](samples/woman.wav)
1. [man](samples/man.wav)

The voices are synthetic. Tell your listeners so.
