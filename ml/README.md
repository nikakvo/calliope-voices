# Malayalam

- Original model: [Aslamsdm/malayalam-tiny-voca](https://huggingface.co/Aslamsdm/malayalam-tiny-voca/tree/605904562cec6ed0b3df74af549a46e4f2fe6e6c)
- License: CC-BY-SA-4.0, see [LICENSE](LICENSE)
- malayalam-tiny-voca by AslamSDM
- Training speech: [malayalam-maya2-jahnavi-20h](https://huggingface.co/datasets/Hansda/malayalam-maya2-jahnavi-20h) by Tamal Hansda (CC BY-SA 4.0), synthetic speech of the Jahnavi voice of Maya 2 Native by Maya Research
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

Exported from the PyTorch checkpoint to ONNX; the weights are the same. The smoothing, rhythm and pauses of the maker's inference code are part of the graph, and so are the voices derived from Jahnavi.

## Voices

0. [jahnavi](samples/jahnavi.wav)
1. [deep](samples/deep.wav)
2. [young](samples/young.wav)
3. [bright](samples/bright.wav)
4. [man](samples/man.wav)
5. [older-man](samples/older-man.wav)

The voice is synthetic. Tell your listeners so, and do not use it to impersonate a person or to deceive people.
