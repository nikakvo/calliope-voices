# Swahili

- Original model: [adoamesh/tiny-voca-swahili](https://huggingface.co/adoamesh/tiny-voca-swahili/tree/e1b97760bc6897b2dd6aae4cacd350197bc0ee85)
- License: CC-BY-SA-4.0, see [LICENSE](LICENSE)
- tiny-voca Kiswahili by adoamesh
- Training speech: [WaxalNLP](https://huggingface.co/datasets/google/WaxalNLP), `swa_tts`, by Google (CC BY-SA 4.0)
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

The noisy pauses at both ends of a sentence are cut off inside the graph, with a fade of 5 ms, and their `durations` are 0; the weights are the same.

## Voices

0. [woman](samples/woman.wav)
1. [woman-2](samples/woman-2.wav)
2. [man](samples/man.wav)
3. [man-2](samples/man-2.wav)
4. [woman-3](samples/woman-3.wav)
5. [woman-4](samples/woman-4.wav)
6. [man-3](samples/man-3.wav)
