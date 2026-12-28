# Hindi

- Original model: [RL10x/tiny-voca-hindi](https://huggingface.co/RL10x/tiny-voca-hindi/tree/e8acd1f7bd063c898f7c4bd9f6f939f256a22597)
- License: CC-BY-4.0, see [LICENSE](LICENSE)
- Tiny Voca Hindi by RL10x
- Training speech: [Rasa](https://huggingface.co/datasets/ai4bharat/Rasa) by AI4Bharat (CC BY 4.0)
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

Exported from the PyTorch checkpoint to ONNX; the weights are the same. The pitch limiter of the maker's inference code is part of the graph.

## Voices

0. [neutral](samples/neutral.wav)
1. [conversation](samples/conversation.wav)
2. [happy](samples/happy.wav)
3. [sad](samples/sad.wav)
4. [angry](samples/angry.wav)
5. [afraid](samples/afraid.wav)
6. [surprised](samples/surprised.wav)
7. [disgusted](samples/disgusted.wav)
