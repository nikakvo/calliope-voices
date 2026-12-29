# Arabic

- Original model: [oddadmix/tiny-voca-arabic-v2.1](https://huggingface.co/oddadmix/tiny-voca-arabic-v2.1/tree/4f367b2eaa60e9c6670cbd808b931d793bbcc983)
- License: Apache-2.0, see [LICENSE](LICENSE)
- tiny-voca-arabic v2.1 by oddadmix, trained on synthetic speech
- `g2p.onnx`: the vowel marks of [CATT](https://github.com/abjadai/catt) by Abjad AI (Apache-2.0, see [LICENSE-g2p](LICENSE-g2p)), file `best_ed_mlm_ns_epoch_178.pt` of its release v2
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

`model.onnx` is the maker's own file, not changed. `g2p.onnx` puts the vowel marks into the text: exported from the PyTorch checkpoint, the search is part of the graph, the weights are stored in 8 bits.

## Voices

0. [assistant-woman](samples/assistant-woman.wav)
1. [assistant-man](samples/assistant-man.wav)
2. [news-woman](samples/news-woman.wav)
3. [news-man](samples/news-man.wav)
4. [story-woman](samples/story-woman.wav)
5. [story-man](samples/story-man.wav)
6. [promo-woman](samples/promo-woman.wav)
7. [promo-man](samples/promo-man.wav)

The voices are synthetic. Tell your listeners so.
