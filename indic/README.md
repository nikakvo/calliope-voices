# Indian languages

- Original model: [RL10x/tiny-voca-indic-30m](https://huggingface.co/RL10x/tiny-voca-indic-30m/tree/87dac47b8a2c3a3f51cdea0c3fbbd5e7a737a311)
- License: CC-BY-4.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE)
- Tiny Voca Indic 30M by RL10x
- Training speech: [Rasa](https://huggingface.co/datasets/ai4bharat/Rasa) by AI4Bharat (CC BY 4.0)
- Based on [tiny-voca](https://github.com/n4ze3m/tiny-voca) by Muhammed Nazeem (Apache-2.0)

## Changes

Exported from the PyTorch checkpoint to ONNX, the weights are stored in 8 bits. The pitch limiter of the maker's inference code is part of the graph. The language of a sound is part of its number: `tokens` = symbol + 84 * language, in the order of `symbols` and `languages` in `model.json`. `voice` = 8 * speaker + style, in the order of `voices`.

## Voices

One woman per language, eight styles. The model also speaks Hindi, Malayalam, Telugu and Urdu; Calliope has voices of their own for these.

Bengali (`bn`)

8. [bn-neutral](samples/bn-neutral.mp3)
9. [bn-conversation](samples/bn-conversation.mp3)
10. [bn-happy](samples/bn-happy.mp3)
11. [bn-sad](samples/bn-sad.mp3)
12. [bn-angry](samples/bn-angry.mp3)
13. [bn-afraid](samples/bn-afraid.mp3)
14. [bn-surprised](samples/bn-surprised.mp3)
15. [bn-disgusted](samples/bn-disgusted.mp3)

Gujarati (`gu`)

104. [gu-neutral](samples/gu-neutral.mp3)
105. [gu-conversation](samples/gu-conversation.mp3)
106. [gu-happy](samples/gu-happy.mp3)
107. [gu-sad](samples/gu-sad.mp3)
108. [gu-angry](samples/gu-angry.mp3)
109. [gu-afraid](samples/gu-afraid.mp3)
110. [gu-surprised](samples/gu-surprised.mp3)
111. [gu-disgusted](samples/gu-disgusted.mp3)

Kannada (`kn`)

40. [kn-neutral](samples/kn-neutral.mp3)
41. [kn-conversation](samples/kn-conversation.mp3)
42. [kn-happy](samples/kn-happy.mp3)
43. [kn-sad](samples/kn-sad.mp3)
44. [kn-angry](samples/kn-angry.mp3)
45. [kn-afraid](samples/kn-afraid.mp3)
46. [kn-surprised](samples/kn-surprised.mp3)
47. [kn-disgusted](samples/kn-disgusted.mp3)

Manipuri (`mni`)

80. [mni-neutral](samples/mni-neutral.mp3)
81. [mni-conversation](samples/mni-conversation.mp3)
82. [mni-happy](samples/mni-happy.mp3)
83. [mni-sad](samples/mni-sad.mp3)
84. [mni-angry](samples/mni-angry.mp3)
85. [mni-afraid](samples/mni-afraid.mp3)
86. [mni-surprised](samples/mni-surprised.mp3)
87. [mni-disgusted](samples/mni-disgusted.mp3)

Marathi (`mr`)

96. [mr-neutral](samples/mr-neutral.mp3)
97. [mr-conversation](samples/mr-conversation.mp3)
98. [mr-happy](samples/mr-happy.mp3)
99. [mr-sad](samples/mr-sad.mp3)
100. [mr-angry](samples/mr-angry.mp3)
101. [mr-afraid](samples/mr-afraid.mp3)
102. [mr-surprised](samples/mr-surprised.mp3)
103. [mr-disgusted](samples/mr-disgusted.mp3)

Odia (`or`)

24. [or-neutral](samples/or-neutral.mp3)
25. [or-conversation](samples/or-conversation.mp3)
26. [or-happy](samples/or-happy.mp3)
27. [or-sad](samples/or-sad.mp3)
28. [or-angry](samples/or-angry.mp3)
29. [or-afraid](samples/or-afraid.mp3)
30. [or-surprised](samples/or-surprised.mp3)
31. [or-disgusted](samples/or-disgusted.mp3)

Punjabi (`pa`)

88. [pa-neutral](samples/pa-neutral.mp3)
89. [pa-conversation](samples/pa-conversation.mp3)
90. [pa-happy](samples/pa-happy.mp3)
91. [pa-sad](samples/pa-sad.mp3)
92. [pa-angry](samples/pa-angry.mp3)
93. [pa-afraid](samples/pa-afraid.mp3)
94. [pa-surprised](samples/pa-surprised.mp3)
95. [pa-disgusted](samples/pa-disgusted.mp3)

Sanskrit (`sa`)

64. [sa-neutral](samples/sa-neutral.mp3)
65. [sa-conversation](samples/sa-conversation.mp3)
66. [sa-happy](samples/sa-happy.mp3)
67. [sa-sad](samples/sa-sad.mp3)
68. [sa-angry](samples/sa-angry.mp3)
69. [sa-afraid](samples/sa-afraid.mp3)
70. [sa-surprised](samples/sa-surprised.mp3)
71. [sa-disgusted](samples/sa-disgusted.mp3)

Sindhi (`sd`)

72. [sd-neutral](samples/sd-neutral.mp3)
73. [sd-conversation](samples/sd-conversation.mp3)
74. [sd-happy](samples/sd-happy.mp3)
75. [sd-sad](samples/sd-sad.mp3)
76. [sd-angry](samples/sd-angry.mp3)
77. [sd-afraid](samples/sd-afraid.mp3)
78. [sd-surprised](samples/sd-surprised.mp3)
79. [sd-disgusted](samples/sd-disgusted.mp3)

Tamil (`ta`)

32. [ta-neutral](samples/ta-neutral.mp3)
33. [ta-conversation](samples/ta-conversation.mp3)
34. [ta-happy](samples/ta-happy.mp3)
35. [ta-sad](samples/ta-sad.mp3)
36. [ta-angry](samples/ta-angry.mp3)
37. [ta-afraid](samples/ta-afraid.mp3)
38. [ta-surprised](samples/ta-surprised.mp3)
39. [ta-disgusted](samples/ta-disgusted.mp3)
