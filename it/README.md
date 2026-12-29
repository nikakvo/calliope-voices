# Italian

- Original model: [carbogninalberto/tiny-voca-it](https://github.com/carbogninalberto/tiny-voca-it/tree/3af29adc2b9dc0a0441fb1d8bb3507e1a7e0fc05)
- License: Apache-2.0, see [LICENSE](LICENSE)
- tiny-voca-it 0.3.0 by carbogninalberto, file `tiny-voca-it.onnx` of the release
- Training speech: [CML-TTS](https://huggingface.co/datasets/ylacombe/cml-tts) (CC BY 4.0, from LibriVox) and synthetic speech of [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) (Apache-2.0)
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

The inputs `emotion` and `intensity` are gone: `voice` picks one of 14 rows of voice and emotion, with the intensity 1. The weights are the same.

## Voices

0. [chiara](samples/chiara.wav)
1. [chiara-joy](samples/chiara-joy.wav)
2. [chiara-sadness](samples/chiara-sadness.wav)
3. [chiara-anger](samples/chiara-anger.wav)
4. [chiara-fear](samples/chiara-fear.wav)
5. [chiara-surprise](samples/chiara-surprise.wav)
6. [chiara-disgust](samples/chiara-disgust.wav)
7. [lorenzo](samples/lorenzo.wav)
8. [lorenzo-joy](samples/lorenzo-joy.wav)
9. [lorenzo-sadness](samples/lorenzo-sadness.wav)
10. [lorenzo-anger](samples/lorenzo-anger.wav)
11. [lorenzo-fear](samples/lorenzo-fear.wav)
12. [lorenzo-surprise](samples/lorenzo-surprise.wav)
13. [lorenzo-disgust](samples/lorenzo-disgust.wav)

The voices are synthetic. Tell your listeners so.
