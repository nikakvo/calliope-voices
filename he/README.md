# Hebrew

- Original model: [thewh1teagle/piper-he-noa](https://huggingface.co/thewh1teagle/piper-he-noa/tree/23f8e06909e9a1e562a50f99df63e3785451379a)
- License: CC-BY-4.0, see [LICENSE](LICENSE)
- Piper voice noa by thewh1teagle, trained on synthetic speech of Chatterbox
- `g2p.onnx`: the reading model [renikud](https://huggingface.co/renikud/renikud/tree/a59c632c8cbac0f8c63f298cad77ef3a3a2547c9) by renikud (CC BY 4.0)

## Changes

This is a Piper voice, not a TinyVoca one (22.05 kHz): the graph has got the inputs of the other voices here, and the length of every sound as a second output. `stress`, `voice`, `pitch_shift` and `pitch_range` have no effect, the stress mark is a sound of its own. The second speaker of the file (ljspeech) is not used. The weights are stored in 16 bits. In `g2p.onnx` the choice of consonant, vowel and stress is part of the graph, its weights are the same.

## Voices

0. [noa](samples/noa.wav)

The voice is synthetic. Tell your listeners so.
