# Telugu

- Original model: [JaiJaya/telugu-tiny-voca](https://huggingface.co/JaiJaya/telugu-tiny-voca/tree/6f450f4fef7a36be33a9d8e253f9a5656cc12bed)
- License: Apache-2.0, see [LICENSE](LICENSE)
- telugu-tiny-voca by JaiJaya, [code](https://github.com/Jaya325/telugu-tiny-voca/tree/d4585afd)
- Training speech: [Rasa](https://huggingface.co/datasets/ai4bharat/Rasa) by AI4Bharat (CC BY 4.0)
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

Exported from the PyTorch checkpoint to ONNX; the weights are the same. The smoothing of pitch, voicing and energy of the maker's inference code is part of the graph; `voice` picks one of six styles of the same speaker. The limiter for loud peaks is not included.

## Voices

0. [book](samples/book.wav)
1. [news](samples/news.wav)
2. [conversation](samples/conversation.wav)
3. [happy](samples/happy.wav)
4. [sad](samples/sad.wav)
5. [surprised](samples/surprised.wav)
