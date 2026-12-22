# Pré-produção por cena

Use os mesmos identificadores em roteiro, quadro de planos, texto de gravação e revisão. Um roteiro curto pode reunir tudo em uma única tabela. Em uma obra longa, organize por sequência e disponibilize os componentes em arquivos navegáveis. Omita campos vazios e adapte ao meio.

## 1. História

Abra com título de trabalho, premissa, duração, gênero, público e formato. Inclua a sinopse com o final para a equipe, mantendo separada qualquer apresentação pública sem spoilers. Faça fichas breves de personagens com desejo, limite, segredo, mudança, voz e sinais visuais. Registre regras do universo, locais e objetos recorrentes.

## 2. Roteiro

Para cada cena, indique ID, intervalo, local, momento, ponto de vista e ação observável. Identifique fala, pensamento, narração e silêncio. Escreva o texto exato. Mostre como a cena altera o que vem depois. Um quadro de acontecimentos não substitui os diálogos de um roteiro completo.

## 3. Direção e som

| Plano | Tempo | Ação e continuidade | Câmera | Som |
|---|---|---|---|---|
| C02.P01 | 00:08–00:12 | A chave entra pela esquerda na mão direita de Lia. Ela para ao ver a fechadura vazia. | Plano médio inclui mão e porta. Aproximar só na descoberta. | Metal, depois um segundo sem música. |
| C02.P02 | 00:12–00:15 | A chave continua na mesma mão. Lia procura alguém no corredor. | Contraplano no eixo do olhar. | Passos fora de quadro. |

Dê espaço à ação e ao cenário. Escolha o corte pela informação que muda. Marque enquadramento, movimento, eixo, luz, transição, objetos, escala relativa e posição inicial e final dos atores. Indique os sons que guiam o olhar, a entrada e saída da música e os pontos que exigem silêncio.

## 4. Material pronto para a equipe

- **Animação.** Forneça cenário, poses de entrada e saída, dimensões de referência, contatos, gesto decisivo, câmera e área de legenda por plano. Se for usada a Sen Yapardın, repasse as referências e os tempos sem modificar a habilidade.
- **Locução.** Agrupe por voz e ID. Separe texto pronunciável, direção de interpretação e pausas. Pensamento pode usar o mesmo timbre com interpretação distinta. Para voz ou vídeo, use o [fluxo compartilhado](../../direcao-de-vozes-elevenlabs/references/fluxo.md). Marque NARRADOR para a narração universal. Separe timbre e cadência recorrentes da intenção de cada fala. Para cada virada, registre a intenção inicial, o fato novo e a reação na palavra certa. Consulte [transições de interpretação](../../direcao-de-vozes-elevenlabs/references/interpretacao.md) na etapa de voz. Evite sussurro e voz fraca por padrão. Mantenha instruções técnicas fora do texto falado. Em obra muda, entregue a sequência sonora.
- **Montagem.** Indique leituras na tela, reações e pontos de sincronização. Atualize os tempos após a gravação real. Marque como estimativa qualquer tempo ainda sem áudio.

## 5. Duração

Para uma primeira estimativa, divida as palavras pela velocidade de leitura em palavras por minuto e multiplique por 60. Use uma leitura de referência quando disponível. Some pausas e ações consecutivas. Em ações simultâneas, use a maior duração. Evite que duas informações essenciais concorram.

Para verificar o relógio, crie um JSON com a duração alvo e os intervalos da montagem principal em segundos. Use ponto decimal. Inclua silêncios como intervalos ou dentro das cenas. Não duplique a faixa principal para camadas simultâneas.

```json
{"alvo":15,"cenas":[{"id":"C01","inicio":0,"fim":8},{"id":"C02","inicio":8,"fim":15}]}
```

Execute `python "<pasta-da-skill>/scripts/tempo.py" montagem.json`. O código de saída 1 indica uma inconsistência. Corrija a causa e repita. O verificador não mede fala nem avalia a história.
