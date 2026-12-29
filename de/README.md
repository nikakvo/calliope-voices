# German

- Original model: [SebastianBodza/Kartoffel-TinyVoca-Nano](https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/tree/fe5ae11e83c24ca3f5fd30f23a6337f861838108)
- License: CC-BY-4.0, see [LICENSE](LICENSE)
- Kartoffel-TinyVoca-Nano v0.3.3 by Sebastian Bodza, speakers f01, f29, m10, m22, m07 and s01
- Trained on synthetic speech, the feelings on speech of [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) (Apache-2.0)
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

`acoustic.onnx` and `vocoder.onnx` are one graph. The inputs `speaker`, `emotion`, `strength` and `noise_scale` are gone: `voice` picks one of 12 rows of speaker and emotion, with strength and noise 1. The pause before the first sound is cut to 43 ms, with a fade of 20 ms. `pitch_shift` and `pitch_range` have no effect. The weights are the same.

## Voices

0. [f01](samples/f01.wav)
1. [f29](samples/f29.wav)
2. [m10](samples/m10.wav)
3. [m22](samples/m22.wav)
4. [m07](samples/m07.wav)
5. [s01](samples/s01.wav)
6. [m10-happy](samples/m10-happy.wav)
7. [m10-sad](samples/m10-sad.wav)
8. [m10-angry](samples/m10-angry.wav)
9. [m22-happy](samples/m22-happy.wav)
10. [m22-sad](samples/m22-sad.wav)
11. [m22-angry](samples/m22-angry.wav)

The voices are synthetic. Tell your listeners so.
