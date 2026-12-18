# Prompts para gerar imagens (Gemini ou ChatGPT)

Dicas gerais:
- Anexe a foto real (`img/usv-lagoa-dos-patos.jpg`) junto com os prompts 1 e 3, e a foto da caixa (`docs/img/caixa-eletronica-2026-12-17.jpg` no repositório) junto com o prompt 2.
- Legenda obrigatória em toda imagem: *"Ilustração gerada por IA."*
- Coloque nomes e setas depois, num editor de imagem. Os geradores costumam errar texto.

## 1. Cap. 1: o USV navegando (imagem de abertura)

```
Crie uma fotografia realista, em alta resolução, de um pequeno barco autônomo de pesquisa
(USV) navegando numa lagoa de água levemente turva, em dia ensolarado, com marola suave.

O barco é um catamarã de cerca de 1,5 m de comprimento:
- dois cascos estreitos e compridos, pintados de laranja vivo, com uma faixa de alumínio
  aparafusada no topo de cada casco;
- os cascos são unidos por travessas de tubo de aço inox polido, com braçadeiras;
- no centro, sobre as travessas, uma maleta estanque rígida preta (tipo Pelican),
  amarrada com corda verde-água;
- saindo da maleta, um mastro curto e fino com uma antena de GPS branca em forma de
  cogumelo no topo;
- sob a popa de cada casco, um pequeno propulsor subaquático preto, deixando uma esteira
  branca na água.

Vista de três quartos, um pouco de cima, como se fotografada da margem a uns 10 metros.
Ao fundo, desfocado, margem de lagoa costeira do sul do Brasil.
Luz natural, cores reais, sem pessoas, sem texto, sem logotipos, sem marcas d'água.
Proporção 16:9.
```

## 2. Cap. 1 ou 5: caixa estanque (versão 2, baseada na foto real)

A 1ª tentativa (18/12) inventou componentes. Agora o pedido é **editar a foto real**, não criar do zero. Anexe `caixa-eletronica-2026-12-17.jpg` (em `fontes/fotos/`).

```
Use a foto anexa como base. É a caixa estanque real de um pequeno barco autônomo.
NÃO troque, NÃO acrescente e NÃO remova nenhum componente: mantenha exatamente a mesma
disposição, formas, cores, cabos e etiquetas que aparecem na foto.

Faça apenas isto:
- recorte só a maleta preta aberta e coloque-a sobre um fundo neutro cinza-claro
  de bancada (remova pedras, pernas, cordas e cascos laranja);
- vista de cima, reta, com a maleta centralizada;
- iluminação uniforme de estúdio, sem sombras duras e sem reflexos fortes;
- nitidez melhor, cores naturais, aparência de foto de manual técnico.

Componentes que devem continuar idênticos, nas mesmas posições:
- à esquerda, uma caixa plástica branca com tampa (caixa de distribuição APISQUEEN,
  com etiqueta azul) e, presos sobre ela, uma controladora preta pequena (Pixhawk 2.4.8)
  e, ao lado, um receptor de rádio preto pequeno (FS-iA6B) com dois fios finos de antena;
- um rádio de telemetria com uma antena preta curta, no canto esquerdo;
- no centro, um módulo pequeno azul e branco com cabos;
- à direita, uma bateria retangular envolta em fita cinza, presa por uma cinta de chapa
  metálica fina, com cabos vermelhos e pretos;
- na parede direita da maleta, quatro prensa-cabos brancos com cabos pretos grossos;
- base de madeira escura no fundo da maleta.

Sem texto, sem rótulos, sem logotipos novos, sem marcas d'água. Proporção 4:3.
```

Se mesmo assim o gerador alterar algum componente, usar a foto real rotulada (`img/caixa_rotulada.png`).

## 3. Cap. 2 ou 3: barco parado em HOLD e piloto na margem

```
Crie uma fotografia realista de uma lagoa costeira do sul do Brasil, fim de tarde,
água calma. A uns 40 metros da margem, um pequeno catamarã autônomo laranja com uma
maleta preta no centro e um mastro curto com GPS branco está parado, sem esteira,
derivando levemente com o vento.
Em primeiro plano, de costas, um piloto na margem segura um rádio controle preto de dois
sticks, com a antena do rádio inclinada de lado (não apontada para o barco).
Ao lado dele, sobre uma mesa dobrável, um notebook aberto e um pequeno rádio de telemetria
com antena vertical num tripé baixo.
Clima de trabalho de campo, luz natural, cores reais,
sem texto, sem logotipos, sem marcas d'água. Proporção 16:9.
```

## 4. Cap. 5: boas práticas de antenas (ilustração esquemática)

```
Crie uma ilustração em estilo infográfico limpo, fundo branco, de um pequeno catamarã
autônomo laranja visto de lado, em corte simplificado, mostrando:
- uma maleta estanque preta no centro;
- um mastro com antena de GPS branca em forma de cogumelo no topo;
- logo abaixo do GPS, no mastro, uma antena preta vertical de telemetria;
- na tampa da maleta, duas antenas finas de fio do receptor, uma vertical e outra
  horizontal, formando 90 graus, afastadas da antena de telemetria;
- dentro da maleta, a bateria embaixo e os cabos de potência longe das antenas.
Use linhas tracejadas suaves para indicar ondas de rádio saindo das antenas.
Cores suaves, traço técnico, sem texto, sem logotipos, sem marcas d'água. Proporção 16:9.
```
