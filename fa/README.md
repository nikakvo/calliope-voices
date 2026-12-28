# Persian

- Original model: [oddadmix/tiny-voca-persian](https://huggingface.co/oddadmix/tiny-voca-persian/tree/1de559f77a885fc5534a07c415dcb109e08f31db)
- License: Apache-2.0, see [LICENSE](LICENSE)
- tiny-voca-persian by oddadmix, trained on synthetic speech
- `g2p.onnx`: [persian-g2p-tiny](https://huggingface.co/mehdi-hf/persian-g2p-tiny/tree/3f6994c82e52628fe948102a7009d281fc9aa99d) by mehdi-hf (MIT, see [LICENSE-g2p](LICENSE-g2p))
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

Exported from the PyTorch checkpoint to ONNX; the weights are the same. The duration calibration and the voicing gate of the maker's inference code are part of the graph. `g2p.onnx` turns text into sounds: the search with 4 beams is part of the graph, the weights are stored in 16 bits.

## Voices

0. [man](samples/man.wav)
1. [woman](samples/woman.wav)
