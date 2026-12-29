# Danish

- Original model: [gowombat/tiny-voca-da](https://huggingface.co/gowombat/tiny-voca-da/tree/25da95097d92c6aa6e9b133ff67d99b86c53804c)
- License: Apache-2.0, see [LICENSE](LICENSE)
- tiny-voca-da by gowombat, on code of [tiny-voca-it](https://github.com/carbogninalberto/tiny-voca-it) by carbogninalberto (Apache-2.0)
- Training speech: [CoRal-tts](https://huggingface.co/datasets/CoRal-project/coral-tts), speaker `mic` (CC0-1.0)
- `g2p.onnx`: made by gowombat with [DeepPhonemizer](https://github.com/as-ideas/DeepPhonemizer) from the [NST lexicon](https://www.nb.no/sprakbanken/ressurskatalog/en/oai-nb-no-sbr-26/) of Språkbanken (CC0-1.0)
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

`model.onnx` is the maker's own file, not changed. `g2p.onnx` reads the words the lexicon does not have: exported from `frontend/da_g2p_nst_v1.pt`, the search is part of the graph, the weights are stored in 8 bits.

## Voices

0. [man](samples/man.wav)

The voice is synthetic. Tell your listeners so, and do not use it to impersonate a person or to deceive people.
