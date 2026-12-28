# Urdu

- Original model: [oddadmix/tiny-voca-urdu](https://huggingface.co/oddadmix/tiny-voca-urdu/tree/fc5e38fbcd857e3f0fcb9f459bc24729f3d19711)
- License: Apache-2.0, see [LICENSE](LICENSE)
- tiny-voca-urdu by oddadmix, trained on synthetic speech
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

Exported from the PyTorch checkpoint to ONNX; the weights are the same. The duration calibration and the voicing gate of the maker's inference code are part of the graph.

## Voices

0. [man](samples/man.wav)
1. [woman](samples/woman.wav)
