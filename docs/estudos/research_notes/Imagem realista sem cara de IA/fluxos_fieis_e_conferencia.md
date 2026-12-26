# Fluxos fiéis à foto original e métodos de conferência

Notas de pesquisa. Buscas e leituras feitas em 25 e 26/12/2026 (UTC). Escopo: alternativas e complementos a "deixar a IA redesenhar a imagem inteira",
para fotos amadoras de celular de quartos de aluguel e pratos de cardápio.

**Como ler as marcas de leitura.** Cada fonte traz uma destas marcas:
- **[íntegra]** a página inteira foi devolvida e lida;
- **[parte]** a página foi aberta e o trecho relevante foi extraído por ferramenta de leitura (as frases entre aspas vieram dessa extração; conferir a
  redação literal na página antes de citar fora deste estudo);
- **[resumo de busca]** só vi o resumo devolvido pelo buscador, sem abrir a página. Vale como pista, não como prova.

**Regras da empresa usadas como filtro** (de `CLAUDE.md` e `DECISOES.md` do projeto): todo trabalho parte da foto original; características fixas e objetos
originais são preservados; só entra decoração solta (sem flor); nenhuma imagem leva texto; o resultado precisa parecer foto profissional real; a correção de
lente e perspectiva foi **recusada pelo dono** para o método atual; sai uma imagem por pedido, então a conferência precisa funcionar com uma única saída.

---

## 1. O que a edição clássica (não generativa) consegue, em que ordem os profissionais a fazem e o que as regras de anúncio permitem

### Takeaway
Ajustes de luz, cor, balanço de branco, nitidez, corte e endireitamento são tratados pelas regras de anúncio como ajuste comum, que não exige aviso, desde
que não mudem como o imóvel é representado; adicionar, remover ou trocar móveis, eletrodomésticos e **decoração** já é "imagem alterada digitalmente", com
aviso e foto original ao lado. A ordem profissional documentada é: cor no arquivo bruto antes de misturar exposições, correção de lente antes de
perspectiva, cor do interior por baixo da camada da janela, ajuste global sem cor no fim.

### Cited Findings

**Regras de anúncio e ética (o que pode ser editado)**
- A CRMLS (Califórnia) diz que "ajustes de iluminação, nitidez, balanço de branco, correção de cor, ângulo, endireitamento, corte e exposição" não contam
  como alteração digital "desde que não mudem como o imóvel é representado"; imagem alterada é a que teve elementos adicionados, removidos ou mudados (móveis,
  eletrodomésticos); a original "deve aparecer no anúncio imediatamente antes ou depois" da editada, que leva o rótulo "digitally altered" ou "virtually
  staged" na descrição. Base: lei AB 723 e Regra 11.5.2, em vigor desde 1/1/2026. Página publicada em 18/12/2025, atualizada em 1/12/2026. **[parte]** —
  [CRMLS, Digitally Altered Images FAQs](https://kb.crmls.org/knowledgebase/digitally-altered-images-faqs/)
- O resumo de busca da mesma FAQ inclui "decor" na definição: imagens mudadas com ferramentas digitais ou IA para "adicionar, remover, substituir ou modificar
  elementos visuais como móveis, eletrodomésticos ou decoração". **[resumo de busca]** — [CRMLS FAQ 2026 (PDF)](https://go.crmls.org/wp-content/uploads/2026/02/2026_Digitally_Altered_Images_FAQs_v1.pdf)
- A ARMLS (Arizona), Regra 8.23, a partir de 28/5/2026: uma foto é "Digitally Altered" quando software ou IA é usado para "adicionar, remover ou mudar
  significativamente o conteúdo"; arrumar bagunça do cômodo, tirar objetos de valor e pôr fogo na lareira contam; "brilho, contraste, cor, corte ou nitidez"
  não contam. Exige marca-d'água de aviso e a foto original logo antes ou depois. Fase educativa de junho/2026 a fevereiro/2027; multa de US$ 200 a partir de
  março/2027. **[parte]** — [ARMLS, Digitally Altered Media](https://armls.com/digitally-altered-media)
- A Canopy MLS (Charlotte), Regras 1.18 e 1.18.1, página atualizada em 17/11/2026: proíbe acrescentar o que "não é fisicamente possível" (vista, dimensões de
  cômodo alteradas, piscina ou lareira inexistente), esconder elementos fora do controle do dono (fios, rodovia) e "esconder defeitos materiais"; permite
  ambientação virtual com bens pessoais ("móveis, espelhos, quadros, plantas") e mudanças cosméticas se "nenhuma mudança estrutural for mostrada ou sugerida";
  o aviso tem de estar **sobre a imagem** e a original tem de vir logo antes ou depois. **[parte]** —
  [Canopy MLS, artigo 104](https://support.canopymls.com/kb/article/104-digital-images-virtual-staging-and-unauthorized-use-of-listing-content)
- A NorthstarMLS (diretrizes propostas, 10/7/2026) aceita "corte, exposição e balanço de cor" e retoque de poeira ou artefato de câmera; proíbe alterações
  que "mudem ou escondam elementos permanentes ou estruturais"; pede ao menos uma foto "Antes" sem alteração de cada cômodo ambientado. **[parte]** —
  [NorthstarMLS, Guidelines for Virtual Staging and AI-Enhanced Listing Photos](https://northstarmls.com/insights/guidelines-for-virtual-staging-and-ai-enhanced-listing-photos/)
- A associação dos corretores dos EUA (NAR), em notícia de 12/10/2026, lembra que o Artigo 12 do Código de Ética exige "true picture" na publicidade e o
  Artigo 2 veda exagero, deturpação ou ocultação de fatos. Cita fornecedores: "Melhore a fotografia, não o imóvel"; ajustes de "exposição, brilho, balanço
  de branco, nitidez e perspectiva" podem ser legítimos; a linha é cruzada quando a edição muda o entendimento de um comprador razoável sobre condição,
  dimensões, conteúdo, estrutura, entorno ou vista. Menciona registros de conformidade que mostrem o que foi alterado e guarda dos originais. **[parte]** —
  [NAR, Big Tech Has a Fix for Keeping Altered Listing Photos More Honest](https://www.nar.realtor/news/real-estate-news/big-tech-has-a-fix-for-keeping-altered-listing-photos-more-honest)
- Airbnb, regras básicas para anfitriões, seção "Listing accuracy": fotos e descrição devem "representar com precisão o espaço oferecido"; o anfitrião deve
  remover conteúdo quando ferramentas digitais tiverem sido usadas para alterar a aparência do anúncio de forma enganosa. **[parte]** —
  [Airbnb, Ground rules for home hosts](https://www.airbnb.com/help/article/2895)
- iFood: segundo reportagens, a empresa orienta parceiros a usar imagens "melhoradas ou geradas por inteligência artificial somente se representarem de
  forma coerente o produto que será entregue"; denúncias podem ir de advertência a exclusão; Procon-SP e Idec entendem que o uso não é proibido e que vale a
  regra geral do Código de Defesa do Consumidor. **[resumo de busca; a página do Tecnoblog devolveu erro 403]** —
  [Tecnoblog](https://tecnoblog.net/noticias/ifood-ate-libera-ia-em-fotos-de-cardapios-mas-recomenda-cautela/)

**Ordem de trabalho documentada**
- Fstoppers (Alex Cooke, 24/3/2026, sobre vídeo de Nathan Cool): (1) balanço de branco manual em Kelvin na câmera; (2) no Lightroom Classic, temperatura e
  matiz ajustados à mão nos arquivos brutos, lendo os valores RGB, e aplicados igualmente a **todos** os quadros que serão misturados (ambiente e flash);
  (3) no Photoshop, correção de cor por camada com máscara; as correções do interior ficam **abaixo** das camadas da janela, senão "mudam as cores da vista
  externa"; no fim, camada carimbada passa pelo filtro Camera Raw para ajustes globais, sem mexer em cor. **[parte]** —
  [Fstoppers, The 3-Step System for Accurate Interior Real Estate Colors](https://fstoppers.com/education/3-step-system-accurate-interior-real-estate-colors-901073)
- "Flambient" é misturar uma exposição com flash e uma com luz ambiente do mesmo interior; "window pull" é equilibrar a janela clara com o interior escuro,
  normalmente com uma exposição para o cômodo e outra para a vista; fontes de dominante de cor citadas: lâmpadas alaranjadas, reflexos verdes, luz azul da
  janela, madeira quente. **[resumo de busca; fonte é fornecedor]** — [Imagen AI, flambient](https://imagen-ai.com/solution/flambient-real-estate-photo-editing/)
- Adobe: aplicar o perfil de correção de lente antes do Upright, porque isso "resulta em melhor análise da imagem para a correção". **[resumo de busca; a
  página de ajuda devolveu erro 403]** — [Adobe, Correct distorted perspective in photos using Upright](https://helpx.adobe.com/lightroom-classic/desktop/process-and-develop-photos/guided-upright-perspective-correction.html)
- Adobe: recomenda aplicar Denoise antes das outras ferramentas, inclusive máscaras de IA e Remove. **[resumo de busca; página devolveu erro 403]** —
  [Adobe, Improve image quality using Camera Raw](https://helpx.adobe.com/camera-raw/using/enhance.html)

**Correção de lente e perspectiva (FORA DO MÉTODO ATUAL: recusada pelo dono em 24/12/2026; registrada só como evidência)**
- Adobe (página de aprendizado, 11/6/2026): marcar "Enable Profile Corrections"; depois Upright, com os modos Level (horizontal), Vertical, Auto (os dois,
  mantendo o máximo da imagem), Full (o mais agressivo, "pode cortar partes da imagem") e Guided; "Constrain Crop" corta a foto para eliminar as áreas
  brancas que a correção cria; por fim, ajuste manual no painel Transform. **[parte]** —
  [Adobe Learn, Fix lens distortion in a photo](https://www.adobe.com/learn/lightroom-classic/web/fix-lens-distortion-photo)
- As regras de anúncio tratam "ângulo, endireitamento" (CRMLS) e "perspectiva" (NAR) como ajuste comum. — [CRMLS](https://kb.crmls.org/knowledgebase/digitally-altered-images-faqs/);
  [NAR](https://www.nar.realtor/news/real-estate-news/big-tech-has-a-fix-for-keeping-altered-listing-photos-more-honest)
- Dado do próprio projeto: endireitar por cálculo reduziu o tombo de 2,30° para 0,19° (cozinha) e de 0,87° para 0,10° (quarto), mas manteve só 81% e 70% da
  foto; no quarto sumiram o pé da cama e parte da cômoda. Arquivo `docs/geradores.md`, seção "Teste: endireitar a foto original antes de gerar", 24/12/2026.

**O que roda sozinho em Python (verificado nesta máquina em 26/12/2026: OpenCV 5.1.0, scikit-image 0.26.0)**
- Existem e foram importadas: `cv2.createCLAHE` (contraste local), `cv2.fastNlMeansDenoisingColored` (ruído), `cv2.createMergeMertens` e
  `cv2.createAlignMTB` (fusão e alinhamento de exposições), `cv2.undistort` e `cv2.warpPerspective` (lente e perspectiva), `cv2.detailEnhance`,
  `skimage.exposure.match_histograms`. O módulo `cv2.xphoto` (balanço de branco pronto) **não** está instalado aqui. Observação própria, sem fonte externa.

### Inferences
- Pelas definições da CRMLS, ARMLS e Canopy, a versão "completa" da empresa (manta, almofada, vaso, tapete acrescentados) seria classificada como imagem
  alterada ou ambientação virtual: permitida, mas com aviso e com a original ao lado. Essas regras valem para serviços de anúncio dos EUA, não para o Airbnb
  no Brasil; servem como referência do padrão do setor. A versão "simples" (só luz e cor) fica do lado dos ajustes comuns.
- A regra do Airbnb é de resultado (não enganar), sem lista de edições permitidas. A proposta pendente do projeto ("o anfitrião precisa ter os objetos no
  quarto antes de publicar") é coerente com ela.
- Fusão de exposições e flambient exigem vários quadros do mesmo ponto. Com uma única foto de celular em JPEG, a edição clássica fica limitada a exposição,
  curvas, balanço de branco, ajustes locais com máscara, ruído e nitidez; janela estourada sem informação não é recuperável sem inventar conteúdo.
- Ordem prática para uma foto única, montada a partir das fontes acima: ruído primeiro (Adobe), lente antes de perspectiva (Adobe; fora do método atual),
  balanço de branco e exposição globais, dominantes de cor por área com máscara (Fstoppers), acabamento global sem cor por último (Fstoppers).
- Habilidade necessária: Lightroom ou Camera Raw exigem operador treinado; as mesmas operações básicas rodam por Python sem intervenção, mas escolher
  *quanto* corrigir é julgamento visual. Um assistente com Python consegue aplicar valores fixos ou medidos; não substitui o olho para o gosto final.

### Gaps
- Não encontrei norma escrita de associação de fotógrafos de imóveis sobre ordem de retoque; a ordem acima vem de um artigo de ensino e da ajuda da Adobe.
- Não consegui abrir as páginas de ajuda da Adobe (erro 403) nem a reportagem do Tecnoblog (403); ficaram como resumo de busca.
- Não li os Termos e Condições do iFood nem regra do Airbnb específica para IA; não encontrei regra brasileira específica para foto de anúncio editada.
- Remoção de objetos (bagunça, fios): a ARMLS conta "declutter" como alteração; a Canopy proíbe esconder fios e defeitos. Não achei regra equivalente
  aplicável ao Brasil.

---

## 2. Ferramentas 2025–2026 de melhoria que dizem preservar o conteúdo: o que cada uma muda nos pixels e onde falham

### Takeaway
Nenhuma ferramenta com modelo generativo garante pixels iguais fora do que foi pedido: a própria OpenAI diz que a máscara é só orientação e que detalhes
podem mudar, e um teste independente mediu o GPT-Image-1 como bom em obedecer e fraco em preservar. Ampliadores e redutores de ruído se dividem entre os que
o fabricante chama de não generativos e os que "adicionam detalhe novo"; os últimos podem trocar texto, textura e rosto.

### Cited Findings

**Modelos de edição de imagem (o gerador em uso)**
- O guia da OpenAI lista `gpt-image-2.6-sunburst` e `gpt-image-2.6-flare`; sobre máscara: "o modelo usa a máscara como orientação" e o mascaramento "é
  inteiramente baseado no pedido"; em edições em várias etapas "detalhes ainda podem mudar". Limitações declaradas: texto, consistência de elementos de
  marca, controle de composição. Sem data na página. **[parte: lidos os primeiros 100 mil caracteres e o trecho final]** —
  [OpenAI, Image generation guide](https://developers.openai.com/api/docs/guides/image-generation?mask-edit-api=image)
- O guia de pedidos do GPT-Image-2.6 manda dizer "change only X" e listar o que preservar (identidade, geometria, disposição, luz, rótulos); admite que
  "edições repetidas ainda podem mudar detalhes que você queria preservar"; e, para regiões que precisam ficar idênticas pixel a pixel, recomenda **compor a
  edição aprovada sobre a imagem original, em vez de confiar só no pedido**. Manda verificar se a edição mudou só o que foi pedido. **[parte]** —
  [OpenAI, GPT Image 2.6 prompting guide](https://developers.openai.com/api/docs/guides/image-prompting?model=gpt-image-2.6)
- GIE-Bench (Apple, arXiv 2505.11493v3, 25/7/2025; 1.080 pares, 9 tipos de edição): o GPT-Image-1 teve a maior acurácia em seguir a instrução (85,00%) e
  "frequentemente introduz mudanças não pedidas em áreas sem relação com a instrução". Preservação nas áreas que deviam ficar iguais: GPT-Image-1 com SSIM
  0,5704 e PSNR 13,36; o melhor modelo (OneDiffusion) com SSIM 0,9585 e PSNR 26,24. **[parte]** — [GIE-Bench](https://arxiv.org/html/2505.11493v3)
- Estudo empírico do GPT-4o (arXiv 2504.05979) relata limites em manter regiões não editadas e em integrar área editada e não editada. **[resumo de busca]**
  — [An Empirical Study of GPT-4o Image Generation Capabilities](https://arxiv.org/pdf/2504.05979)

**Preenchimento generativo limitado a máscara**
- Documentação do Diffusers (v0.43.0): modelos treinados para preenchimento criam transição mais natural e por isso "têm mais chance de mudar a área fora da
  máscara"; quando preservar essa área importa, usar `VaeImageProcessor.apply_overlay()` para forçá-la a ficar igual, "à custa de transições menos
  naturais"; `blur_factor` suaviza a borda da máscara; `padding_mask_crop` recorta a área, gera em resolução maior e sobrepõe na original. **[íntegra]** —
  [Hugging Face Diffusers, Inpainting](https://huggingface.co/docs/diffusers/using-diffusers/inpaint)
- Blended Latent Diffusion (Avrahami, Fried, Lischinski; SIGGRAPH 2023): o modelo de difusão latente tem "incapacidade inerente" de reconstruir a imagem com
  exatidão; os autores corrigem isso por otimização e tratam máscaras finas à parte. **[parte: resumo do artigo]** — [arXiv 2206.02779](https://arxiv.org/abs/2206.02779)

**Ampliação, nitidez e ruído**
- Topaz Gigapixel, modelos "Core": o fabricante os chama de "não generativos"; Standard 2 mantém "detalhe e estrutura fiéis à entrada"; High Fidelity 3
  preserva "estrutura e realismo da imagem original"; Low Resolution 2 usa "reconstrução inteligente" para recuperar detalhe. Sem data na página. **[parte]**
  — [Topaz, Core Models](https://docs.topazlabs.com/topaz-gigapixel/enhancements/ai-models/core-models)
- Topaz, modelos generativos: Redefine foi "projetado para adicionar detalhe novo e reconstruir estrutura quando a informação original falta"; tem modos
  realista (None, Subtle) e criativo (Low a Max) e controle de textura; "se o trabalho exige exatidão, use o modelo core"; Wonder 3 "preserva texto,
  logotipos e detalhes finos **quando a qualidade da fonte permite**"; os generativos "são para imagens pequenas". **[parte]** —
  [Topaz, Generative Models](https://docs.topazlabs.com/topaz-gigapixel/enhancements/ai-models/generative-models)
- Hallucination Score (Samsung AI Center Toronto, arXiv 2507.14367v2, 8/1/2026): alucinação em super-resolução generativa é conteúdo "perceptualmente
  incorreto" em relação à entrada; os modelos "podem trocar completamente um texto ou alterar rostos para outra identidade"; exemplo de penas acrescentadas a
  uma pedra; "as métricas existentes são insuficientemente sensíveis"; PSNR e SSIM premiam borrão; distâncias de características DINO e CLIP acompanham
  melhor a nota dada por GPT-4o. **[parte: primeiros 100 mil caracteres]** — [arXiv 2507.14367](https://arxiv.org/html/2507.14367v2)
- Adobe Camera Raw: Denoise reduz ruído por IA; Raw Details mantém a resolução; Super Resolution dobra largura e altura; não dá para reaplicar a uma imagem
  já aprimorada. Os resumos divergem sobre aceitar JPEG. **[resumo de busca; página com erro 403]** — [Adobe, Enhance](https://helpx.adobe.com/camera-raw/using/enhance.html)
- DxO PureRAW 6 (março/2026) exige arquivo RAW original e não aceita HEIF nem RAW de celular. **[resumo de busca]** —
  [PetaPixel, 3/3/2026](https://petapixel.com/2026/03/03/dxo-wants-pureraw-6-to-be-the-first-step-in-your-photo-editing-workflow/)

**Reiluminação por IA**
- IC-Light (repositório oficial; Apache-2.0; artigo no ICLR 2025): modelos `iclight_sd15_fc` (texto + primeiro plano) e `iclight_sd15_fbc` (texto + primeiro
  plano + fundo); é difusão latente; a página **não afirma** que os pixels de entrada ficam iguais; as demonstrações usam remoção de fundo (BRIA RMBG 1.4,
  de uso não comercial; recomenda BiRefNet para uso comercial). **[parte]** — [lllyasviel/IC-Light](https://github.com/lllyasviel/IC-Light)
- O artigo do IC-Light afirma, por ablação dos próprios autores, que impor consistência de transporte de luz melhora a preservação de propriedades
  intrínsecas como albedo e detalhes. Um teste de terceiros (HumanOLAT, arXiv 2508.09137) diz que o modelo "falha consistentemente" em preservar detalhes de
  rosto como cor dos olhos e forma da boca. **[resumo de busca para ambos]** —
  [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/1cce374fec7829c24a97ae0e91cd0999-Paper-Conference.pdf); contraponto em
  [HumanOLAT](https://arxiv.org/pdf/2508.09137)
- LightLab (Google e universidades, arXiv 2505.09608, SIGGRAPH 2025): controle paramétrico de intensidade e cor de fontes de luz visíveis em uma única
  imagem de interior, por difusão. LightCtrl (arXiv 2603.15555, março/2026): reiluminação de imagem única com controle contínuo. **[resumo de busca]** —
  [LightLab](https://arxiv.org/abs/2505.09608); [LightCtrl](https://arxiv.org/html/2603.15555v1)

### Inferences
- Para foto de celular em JPEG, as ferramentas que dependem de RAW (DxO PureRAW; Raw Details da Adobe) não se aplicam.
- "Não generativo" é rótulo do fabricante (Topaz). Qualquer rede de ampliação estima detalhe que a foto não registrou; a diferença é de grau. O risco
  cresce com imagem pequena e com modo "criativo", justamente onde a Topaz manda usar os generativos.
- Reiluminação por difusão (IC-Light, LightLab, LightCtrl) regenera a imagem inteira num espaço comprimido; pelo que as fontes dizem, pode servir como
  **referência de luz e cor** a ser transferida para os pixels originais (pergunta 3), não como imagem final com garantia de conteúdo.
- O gerador em uso se comporta como as fontes descrevem: o histórico do projeto (`docs/geradores.md`) registra faixa de comando do forno sumida,
  guarda-roupa inclinado, franja criada na manta, terceiro banquinho, emendas nos azulejos, painel da janela canelado, pés cilíndricos virando quadrados e
  letras inventadas na marca do forno.

### Gaps
- Não pesquisei até a fonte ferramentas de gradação de cor por IA ou transferência de LUT que afirmem não tocar no conteúdo; não posso descrever o que mudam.
- Não confirmei na fonte se o Denoise da Adobe aceita JPEG em 2026 nem se existe ferramenta de IA que só devolve valores de controles (a página da Imagen AI
  deu erro 404).
- Não achei teste independente do GPT-Image-2.6 em preservação; o dado medido é do GPT-Image-1 (2025).
- Não achei sucessor oficial do IC-Light com data e versão confirmadas na fonte; o repositório cita um modelo alternativo e novidades para Flux, sem detalhes.

---

## 3. Devolver os pixels originais: alinhar a saída da IA, aproveitar só luz e cor, e os limites quando a geometria muda

### Takeaway
A recomendação de compor a edição sobre a original vem da própria OpenAI, e a técnica é simples quando a saída está alinhada: num teste sintético feito aqui,
transferir só a luz e a cor de baixa frequência manteve o detalhe fino original (SSIM 0,998 contra 0,869 da saída). O limite é a geometria: alinhamento
global corrige deslocamento e leve mudança de câmera, não um pé de móvel redesenhado.

### Cited Findings
- OpenAI: para regiões idênticas pixel a pixel, compor a edição aprovada sobre a imagem original em vez de confiar no pedido. **[parte]** —
  [OpenAI, GPT Image 2.6 prompting guide](https://developers.openai.com/api/docs/guides/image-prompting?model=gpt-image-2.6)
- Diffusers: `apply_overlay(mask, init_image, repainted_image)` força a área fora da máscara a ficar igual, com transição menos natural; borrar a máscara
  suaviza a emenda. **[íntegra]** — [Diffusers, Inpainting](https://huggingface.co/docs/diffusers/using-diffusers/inpaint)
- O GIE-Bench precisa alinhar a imagem editada à original **antes de medir**: pontos SIFT, casamento FLANN e transformação afim; só depois calcula o erro
  nas regiões que deviam ficar iguais. **[parte]** — [GIE-Bench](https://arxiv.org/html/2505.11493v3)
- Tutorial do OpenCV: SIFT + teste de razão de Lowe (0,7) + `cv.findHomography(src, dst, cv.RANSAC, 5.0)`; o exemplo só calcula a homografia com mais de 10
  bons casamentos; a máscara devolvida separa pontos coerentes (inliers) dos demais. São valores de exemplo, não limites validados. **[parte]** —
  [OpenCV, Feature Matching + Homography](https://raw.githubusercontent.com/opencv/opencv/4.x/doc/py_tutorials/py_feature2d/py_feature_homography/py_feature_homography.markdown)
- Modos de mesclagem (W3C, Compositing and Blending Level 1, versão de 21/3/2024): "luminosity" cria a cor com a luminosidade da camada de cima e matiz e
  saturação da de baixo; "color" faz o inverso; Lum(C) = 0,3·R + 0,59·G + 0,11·B. **[parte]** — [W3C, §10.2.3 e §10.2.4](https://www.w3.org/TR/compositing-1/)
- Kornia lista casadores aprendidos (LoFTR, LightGlue) que casam duas imagens numa chamada. **[parte; a página não dá detalhes do LoFTR]** —
  [Kornia, feature](https://kornia.readthedocs.io/en/latest/feature.html)
- Disponíveis nesta máquina (importadas em 26/12/2026): `cv2.SIFT_create`, `cv2.ORB_create`, `cv2.findHomography`, `cv2.findTransformECC`,
  `cv2.calcOpticalFlowFarneback`, `cv2.seamlessClone`, `skimage.registration.optical_flow_tvl1`, `skimage.exposure.match_histograms`. Kornia, PyTorch e LPIPS
  **não** estão instalados. Observação própria.

**Teste próprio, sintético (26/12/2026; uma imagem; não é saída real do gerador)**

Entrada: `docs/testes/2026-12-23-r6-1-areia.jpg` (1536×1024). "Saída de IA" simulada por cálculo: cantos deslocados de 7 a 9 px, desfoque (sigma 1,2), imagem
mais clara e quente, um quadrado de 110 px espelhado (objeto alterado) e um círculo liso novo (objeto acrescentado).

| Medida | Resultado |
|---|---|
| SSIM e PSNR sem alinhar | 0,787 e 21,5 dB |
| Pontos SIFT: bons casamentos e coerentes | 110 bons, 108 coerentes (98%) |
| Deslocamento dos 4 cantos, estimado × real (px) | 7,3 / 7,1 / 9,6 / 8,1 × 7,2 / 7,6 / 9,4 / 7,8 |
| SSIM e PSNR depois de alinhar | 0,884 e 22,6 dB |
| ΔE 2000 médio (original × saída alinhada) | 7,4 |
| Híbrido: original + diferença de baixa frequência em Lab (sigma 25) | detalhe fino com SSIM 0,998 contra a original (saída alinhada: 0,869) |
| Luz e cor transferidas ao híbrido | ΔE 2000 médio de 1,2 entre híbrido e saída |
| Mapa de bordas por blocos de 64 px | os 2 piores blocos caíram sobre o objeto alterado; o objeto novo liso **não** apareceu entre os 5 piores; 3 dos 5 eram falso alarme |

Fórmula do híbrido: `híbrido = original + (borrão(saída alinhada) − borrão(original))`, nos três canais Lab. Limites do teste: uma imagem, deformação
artificial e global; saída real de gerador muda geometria localmente e não foi testada.

### Inferences
- Fluxo híbrido possível com o que foi verificado: (a) gerar; (b) alinhar a saída à original por pontos; (c) transferir só luz e cor de baixa frequência
  para a original, ou usar o modo "luminosity"/"color"; (d) colar da saída apenas as regiões de decoração nova, com máscara de borda suave; (e) conferir.
  Isso atende "a foto real é a base" melhor que entregar a saída do gerador inteira.
- Separação de frequências (detalhe fino da original, tons largos da IA) é o mesmo cálculo do item (c). A escolha do raio é o ponto sensível: raio pequeno
  traz textura inventada junto; raio grande perde sombras de contato e reflexos novos, que são justamente o ganho de realismo do Padrão 02.
- Limites quando a geometria muda: homografia descreve só mudança global de câmera. Se o gerador redesenhou um objeto (pé, puxador, azulejo), a luz
  transferida forma halo ou sombra fantasma em volta dele, e o objeto novo colado traz sombras que caem sobre superfícies originais. Fluxo óptico alinha
  localmente, mas pode arrastar a textura original para a forma errada. Não encontrei fonte que meça isso; é raciocínio.
- Poucos pontos coerentes ou cantos muito deslocados indicam que a saída mudou enquadramento ou perspectiva; nesse caso o híbrido não é seguro e a saída
  deve ser tratada como reprovada ou entregue com o defeito declarado (regra de uma imagem por pedido).
- Habilidade: no Photoshop, camadas, máscaras e modos de mesclagem pedem operador treinado. Em Python, alinhamento e transferência rodam sem intervenção;
  a máscara da decoração nova precisa ser desenhada por alguém ou gerada por diferença e revisada. O dono, sem programar, pode pedir ao assistente e julgar o
  lado a lado.
- O híbrido muda a identidade aprovada do método (hoje a entrega é a saída do gerador). É proposta para decisão do dono, não ajuste silencioso.

### Gaps
- Sem teste com par real (foto original do cliente × saída do GPT Image 2.6): as fotos de cliente ficam no Google Drive, fora deste repositório.
- Sem fonte publicada com limites numéricos (quantos pontos coerentes, quantos pixels de deslocamento) para aceitar um alinhamento.
- Não li documentação de mistura por pirâmide nem de `seamlessClone` (a documentação do OpenCV devolveu erro 403); só confirmei que as funções existem.
- Não encontrei estudo que compare transferência só de luminância com transferência de baixa frequência em fotos de interiores.

---

## 4. Medir fidelidade: o que cada métrica capta, como os testes acadêmicos medem preservação e que limites existem

### Takeaway
Os testes acadêmicos medem preservação **só na região que devia ficar igual**, depois de alinhar, com PSNR, SSIM, LPIPS e erro quadrático, e medem a
estrutura por características DINO. Não encontrei nenhum limite publicado de "aprovado/reprovado"; os números servem para comparar e para apontar onde
olhar. Como o método da empresa muda a luz de propósito, métricas de pixel caem mesmo quando os objetos estão intactos.

### Cited Findings
- PIE-Bench (Ju et al., "Direct Inversion", arXiv 2310.01506, outubro/2023): 700 imagens, 10 tipos de edição; o código de avaliação lista
  `structure_distance`, `psnr_unedit_part`, `lpips_unedit_part`, `mse_unedit_part`, `ssim_unedit_part` e três similaridades CLIP; a máscara marca com 1 a
  parte a editar. **[parte: resumo do artigo e README; o PDF excedeu o limite de tamanho]** —
  [arXiv 2310.01506](https://arxiv.org/abs/2310.01506); [cure-lab/PnPInversion](https://github.com/cure-lab/PnPInversion)
- Outros artigos descrevem o protocolo do PIE-Bench assim: fundo é tudo fora da máscara anotada à mão; PSNR, LPIPS, MSE e SSIM são calculados entre os
  fundos; a distância de estrutura vem da autossimilaridade de características DINO-ViT. **[resumo de busca]** —
  [alphaXiv, PIE-Bench](https://alphaxiv.org/benchmarks/the-chinese-university-of-hong-kong/pie-bench)
- GIE-Bench: máscara do objeto por GroundingDINO + Grounded SAM, invertida; alinhamento por SIFT + FLANN + afim; depois MSE, SSIM, PSNR e CLIP mascarados.
  Os autores avisam que a ordem dos modelos por CLIP e por pixel pode divergir (o GPT-Image-1 vai melhor em CLIP: 0,9485 mascarado) e sugerem escolher a
  métrica conforme importe preservação semântica ou de pixel. **[parte]** — [GIE-Bench](https://arxiv.org/html/2505.11493v3)
- LPIPS (Zhang et al., CVPR 2018): PSNR e SSIM são "funções simples e rasas" que não captam muitas nuances da percepção humana; características profundas
  superam as métricas anteriores no conjunto dos autores. **[parte: resumo]** — [arXiv 1801.03924](https://arxiv.org/abs/1801.03924)
- DreamSim (Fu et al., NeurIPS 2023): métricas correntes operam "no nível de pixels e recortes" e perdem disposição, pose e conteúdo semântico; o DreamSim
  "foca fortemente em objetos de primeiro plano e conteúdo semântico, sendo também sensível a cor e disposição". **[parte: resumo]** —
  [arXiv 2306.09344](https://arxiv.org/abs/2306.09344)
- Hallucination Score: PSNR e SSIM têm correlação positiva com a nota de alucinação porque favorecem borrão; métricas sem referência (MUSIQ, nitidez) têm
  correlação negativa porque ignoram fidelidade; DINO e CLIP acompanham melhor. **[parte]** — [arXiv 2507.14367](https://arxiv.org/html/2507.14367v2)
- PixLens (arXiv 2410.05710, 8/10/2024): avalia edição com detecção de objetos + SAM; critica avaliações que dependem de CLIP ou de pessoas e a falta de
  imagem de referência pós-edição. **[parte: resumo]** — [arXiv 2410.05710](https://arxiv.org/abs/2410.05710)
- scikit-image 0.26.0: `structural_similarity(..., full=True)` devolve também o mapa de SSIM por pixel; recomenda informar `data_range`; para reproduzir
  Wang et al., `gaussian_weights=True`, `sigma=1.5`, `use_sample_covariance=False`. O módulo traz ainda PSNR, MSE, NRMSE, informação mútua normalizada e
  distância de Hausdorff. **[parte]** — [scikit-image, skimage.metrics](https://scikit-image.org/docs/stable/api/skimage.metrics.html)
- Diferença de cor: ΔE*ab ≈ 2,3 corresponde a uma diferença apenas perceptível (atribuído a Sharma, 2003); o CIELAB não é tão uniforme quanto se pretendia
  em cores saturadas; o CIEDE2000 corrige isso; em impressão o limite típico é 2,0, com processos que aceitam até 5,0. **[parte; fonte secundária]** —
  [Wikipedia, Color difference](https://en.wikipedia.org/wiki/Color_difference)

**Quadro por métrica** (o que capta vem das fontes acima; a coluna "Python aqui" é observação própria de 26/12/2026)

| Verificação | Capta | Não capta | Python aqui? |
|---|---|---|---|
| PSNR, MSE | diferença pixel a pixel | percepção; cai com qualquer mudança de luz; premia borrão | sim (scikit-image) |
| SSIM e mapa de SSIM | estrutura local; o mapa aponta *onde* mudou | troca de conteúdo com estrutura parecida; sensível a desalinhamento | sim |
| LPIPS | diferença perceptual por rede | contagem de objetos; qual objeto mudou | precisa instalar PyTorch e baixar pesos |
| Similaridade DINO / CLIP, DreamSim | semântica e disposição global | detalhe pequeno (puxador, tomada); CLIP dá nota alta com pixels bem diferentes | precisa instalar e baixar modelos |
| Pontos SIFT/ORB + homografia | deslocamento, mudança de enquadramento e perspectiva | objeto redesenhado no mesmo lugar | sim (OpenCV) |
| LoFTR / LightGlue | casamento em áreas lisas, onde SIFT acha poucos pontos | idem | precisa instalar Kornia e PyTorch |
| Mapas de borda (Canny) e linhas (Hough/LSD) | contornos, prumo, juntas de azulejo | superfícies lisas; dá falso alarme (ver teste) | sim |
| OCR | texto que surgiu ou mudou (regra "sem texto"; marca inventada) | texto ilegível ou muito pequeno | precisa instalar Tesseract ou EasyOCR |
| Detecção e contagem de objetos | objeto a mais ou a menos ("exactly two stools") | diferença de forma do mesmo objeto | precisa instalar modelo detector |
| ΔE 2000 em áreas de referência | desvio de cor de parede, madeira, lençol | não distingue correção desejada de desvio indesejado | sim |

### Inferences
- Não há limite publicado que diga "SSIM acima de X = objetos preservados". Os números do GIE-Bench (0,96 no melhor, 0,57 no GPT-Image-1) são de edições
  pontuais em outro conjunto; não se transportam para um método que muda a luz da cena inteira. Qualquer limite interno teria de ser calibrado com imagens
  da própria empresa já aprovadas e reprovadas pelo dono.
- Para o caso da empresa, a combinação mais informativa com uma única saída é: (1) pontos + homografia para saber se a câmera "andou"; (2) mapa de SSIM ou
  de bordas **depois de alinhar e de igualar a luz**, usado como mapa de calor que indica onde ampliar; (3) OCR para texto novo; (4) ΔE em áreas fixas
  (o projeto já mede claridade L e tom b em azulejo, geladeira, lençol e armário, em `docs/geradores.md`).
- No teste sintético desta pesquisa, o mapa de bordas achou o objeto alterado, perdeu o objeto novo liso e deu três falsos alarmes em cinco. Mapa
  automático orienta o olho; não aprova nem reprova sozinho.
- ΔE ≈ 2,3 é limiar de percepção em amostras lado a lado, e 2 a 5 é tolerância de impressão. Em foto com luz corrigida de propósito, ΔE alto é esperado; o
  uso útil é comparar o *tom* (por exemplo, madeira ficou mais vermelha?) e não exigir ΔE baixo.
- Contagem de objetos por detector serviria para a regra de quantidade exata, mas exige instalar modelo pesado; a contagem manual pela lista de fixos do
  cômodo faz o mesmo serviço com uma imagem por pedido.

### Gaps
- Não li o texto integral do artigo do PIE-Bench (PDF acima do limite da ferramenta); as definições exatas vieram de terceiros e do README.
- Não encontrei limites práticos publicados para nenhuma métrica aplicados a foto de imóvel ou comida editada.
- Não testei LPIPS, DINO, CLIP, DreamSim, LoFTR, OCR nem detectores nesta máquina (não instalados).
- Não encontrei teste acadêmico específico de preservação em interiores ou em comida.

---

## 5. Protocolo de inspeção manual

### Takeaway
Não encontrei protocolo publicado para inspeção de foto de imóvel editada por IA; o roteiro abaixo é proposta montada a partir das instruções de verificação
da OpenAI, dos tipos de alucinação descritos na literatura, das proibições das regras de anúncio e dos erros já registrados no próprio projeto.

### Cited Findings
- OpenAI manda verificar se a edição "mudou só o que foi pedido" e se identidades, formas de produto, rótulos e detalhes de referência ficaram intactos; para
  edição local, especificar objetos vizinhos que devem ficar iguais. **[parte]** —
  [OpenAI, GPT Image 2.6 prompting guide](https://developers.openai.com/api/docs/guides/image-prompting?model=gpt-image-2.6)
- Limitações declaradas do modelo: texto, consistência de elementos de marca, posicionamento preciso em composições estruturadas. **[parte]** —
  [OpenAI, Image generation guide](https://developers.openai.com/api/docs/guides/image-generation?mask-edit-api=image)
- Tipos de erro descritos em super-resolução generativa: texto trocado ou ilegível, rostos alterados, textura semanticamente errada (penas numa pedra).
  **[parte]** — [Hallucination Score](https://arxiv.org/html/2507.14367v2)
- O GPT-Image-1 erra mais em edições de disposição e tamanho e mexe em áreas sem relação com o pedido. **[parte]** — [GIE-Bench](https://arxiv.org/html/2505.11493v3)
- O que as regras de anúncio proíbem mudar: dimensões e proporções do cômodo, elementos permanentes ou estruturais, vista e entorno, defeitos. **[parte]** —
  [Canopy MLS](https://support.canopymls.com/kb/article/104-digital-images-virtual-staging-and-unauthorized-use-of-listing-content);
  [NorthstarMLS](https://northstarmls.com/insights/guidelines-for-virtual-staging-and-ai-enhanced-listing-photos/);
  [NAR](https://www.nar.realtor/news/real-estate-news/big-tech-has-a-fix-for-keeping-altered-listing-photos-more-honest)
- Erros já observados no projeto com o gerador em uso (`docs/geradores.md`, 24/12/2026): faixa de comando do forno sumida; guarda-roupa inclinado; franja
  criada na manta; terceiro banquinho; emendas novas nos azulejos; painel liso da janela canelado; pés cilíndricos virando quadrados; marca do forno com
  letras inventadas; madeira mais saturada e piso mais amarelo.

### Inferences
Roteiro proposto, com a original e a saída lado a lado, na mesma escala (regra do projeto: comparação sempre lado a lado):
1. **Quadro inteiro, 10 segundos:** o enquadramento mudou? Paredes, teto e piso ocupam o mesmo lugar? O cômodo parece maior ou menor?
2. **Contagem pela lista de fixos do cômodo:** cada móvel, eletrodoméstico, banquinho, quadro, luminária, tomada e interruptor é contado nas duas imagens.
   Número diferente reprova.
3. **Ampliar a 100% ou mais, nesta ordem:**
   - texto, marcas e painéis (forno, geladeira, etiquetas): letras inventadas ou texto novo; a regra da empresa é imagem sem texto acrescentado;
   - pés, puxadores, dobradiças e botões: quantidade, forma (cilíndrico × quadrado) e posição;
   - padrões repetidos: juntas de azulejo, tábuas do piso, trama de tecido; contar fiadas e procurar emendas novas ou desaparecidas;
   - esquadrias: número de painéis, folhas e travessas da janela; superfície lisa × canelada;
   - tomadas, interruptores, registros e ralos: presença e lugar;
   - reflexos e espelhos: mostram algo que não existe no cômodo? A fonte de luz refletida bate com a real?
   - bordas da decoração nova: recorte, sombra de contato, objeto original cortado ou coberto atrás dela;
   - vista da janela e o que aparece por portas abertas.
4. **Retas:** verticais de portas, guarda-roupa e geladeira, e horizontais de bancada e rodapé, comparadas com a original (o guarda-roupa inclinado já
   apareceu). O dono recusou *corrigir* a perspectiva; conferir se a IA não a *piorou* continua valendo.
5. **Cor e material das superfícies fixas:** parede, piso, madeira e bancada mantêm cor e acabamento (madeira não avermelhou, piso não amarelou).
6. **Registro:** cada defeito anotado com o lugar. Pela regra de uma imagem por pedido, a imagem segue com o defeito declarado, sem nova geração.

- Para cardápio, a mesma lógica: contar itens e porções, conferir ingredientes visíveis, tamanho relativo ao prato, louça e fundo. A orientação atribuída ao
  iFood é representar de forma coerente o produto entregue.
- Habilidade: nenhuma técnica; pede atenção e a lista de fixos preenchida antes. Um assistente com Python pode preparar o lado a lado, recortes ampliados
  das regiões da lista e um mapa de diferenças para guiar o olho; a decisão continua humana.

### Gaps
- Não encontrei protocolo de inspeção publicado por associação de fotografia de imóveis nem por plataforma.
- Não há dado sobre quanto tempo ou quantas ampliações bastam para pegar a maioria dos erros; o roteiro não foi testado com medida de acerto.
- A lista de regiões parte de poucas amostras do projeto (uma por pedido); outros tipos de erro podem existir.

---

## 6. Procedência e aviso: C2PA / Content Credentials, rótulos de plataforma e o que sobra depois de reexportar

### Takeaway
A OpenAI declara que imagens geradas pelo ChatGPT ou pela API levam metadado C2PA e marca-d'água SynthID, mas que isso não diz se nem quanto a imagem foi
editada, não guarda o pedido e se perde em captura de tela ou conversão de arquivo. Não é prova do que foi alterado; o registro próprio é que cumpre esse
papel.

### Cited Findings
- OpenAI (página "atualizada há 14 dias" na leitura de 25/12/2026, sem data absoluta): "imagens geradas com o ChatGPT ou a API da OpenAI incluem os dois
  sinais" (C2PA e SynthID); a cobertura "pode variar por produto, modelo, caminho de exportação, tipo de arquivo e data de criação"; os sinais "não incluem
  detalhes sobre o usuário, a organização ou o pedido"; as credenciais "podem se perder em ações do dia a dia, como captura de tela ou conversão de
  arquivo"; corte forte, compressão ou edição substancial podem tornar a marca-d'água indetectável; o sinal "não mostra se, nem em que medida, o conteúdo
  foi gerado ou editado" e a marca "não diz se o modelo estava editando conteúdo enviado pelo usuário"; `openai.com/verify` não confirma que o conteúdo é
  exato, sem edição, de propriedade legal ou apresentado no contexto certo. **[parte]** —
  [OpenAI Help, Provenance signals in content processed by OpenAI tools](https://help.openai.com/en/articles/8912793)
- C2PA, perguntas frequentes (atualizadas em 2/9/2025): o metadado "pode ser removido por descuido ou de propósito"; qualquer mudança no conteúdo quebra o
  vínculo criptográfico; "Durable Content Credentials" usam marca-d'água invisível ou impressão digital para reencontrar a credencial removida. **[parte]** —
  [C2PA FAQs](https://c2pa.org/faqs/)
- IPTC, 18/3/2026, sobre estudo da *Indicator*: conteúdo de modelos da OpenAI foi rotulado corretamente como IA por LinkedIn, Pinterest e YouTube; OpenAI e
  Google usam manifesto C2PA com valores IPTC Digital Source Type; a Meta AI usa o campo IPTC no XMP; o Instagram lê o campo IPTC, não o C2PA; o LinkedIn lê
  C2PA, não IPTC. **[parte]** — [IPTC, AI disclosure on social media: a work in progress](https://iptc.org/news/ai-disclosure-on-social-media-a-work-in-progress/)
- Um teste de 2025 com oito plataformas não achou nenhuma que preservasse o manifesto num vídeo com credencial. **[resumo de busca; fonte secundária]** —
  [Wikipedia, Content Credentials](https://en.wikipedia.org/wiki/Content_Credentials)
- Observação própria (26/12/2026): os 20 arquivos JPEG em `docs/testes/` não contêm as sequências de bytes `c2pa` nem `jumb` (caixa onde o manifesto fica).
  São imagens reexportadas ou montagens lado a lado, então o resultado é compatível com a perda descrita pela OpenAI, sem provar onde ela ocorreu.

### Inferences
- O PNG baixado direto do OpenArt pode ou não trazer o manifesto: a OpenAI diz que a cobertura varia por caminho de exportação, e o OpenArt é um
  intermediário. Isso se verifica em um minuto, enviando o arquivo baixado a `openai.com/verify` ou lendo o arquivo com uma ferramenta C2PA.
- Um rótulo automático "feito com IA" numa plataforma pode aparecer ou não conforme o arquivo foi reexportado. Depender disso para avisar o cliente final
  não é confiável; o aviso, se devido, precisa ser dado pelo anunciante (texto do anúncio), já que a imagem da empresa não leva texto.
- Montar o lado a lado ou converter para JPEG apaga a credencial. Para manter a prova técnica, guardar também o arquivo exatamente como veio do gerador.
- A credencial, mesmo intacta, registra "passou por ferramenta da OpenAI"; não registra que o guarda-roupa foi preservado. A prova do que mudou é o par
  original + saída + comparação guardado pela empresa.

### Gaps
- Não verifiquei se o OpenArt entrega o manifesto C2PA nos arquivos do GPT Image 2.6 (os PNG originais não estão no repositório).
- A página do vocabulário IPTC Digital Source Type veio sem as definições; não pude citar o valor exato para imagem real editada por IA.
- Não encontrei regra do Airbnb ou do iFood que exija rótulo de IA nem informação sobre o que essas plataformas fazem com metadados no envio.
- Não li a especificação técnica C2PA, só as perguntas frequentes. Páginas da Adobe sobre Content Credentials no Photoshop devolveram erro 403.

---

## 7. Registros a guardar por trabalho para provar o que foi alterado

### Takeaway
As regras de anúncio pedem a foto original exibida junto da editada, a NAR fala em registros que mostrem o que foi alterado, e a OpenAI avisa que o
metadado não guarda o pedido: o conjunto original + pedido + configuração + saída intacta + comparação precisa ser guardado pela própria empresa.

### Cited Findings
- A original deve acompanhar a imagem alterada no anúncio: CRMLS, ARMLS e Canopy exigem; a NorthstarMLS recomenda. **[parte]** —
  [CRMLS](https://kb.crmls.org/knowledgebase/digitally-altered-images-faqs/); [ARMLS](https://armls.com/digitally-altered-media);
  [Canopy](https://support.canopymls.com/kb/article/104-digital-images-virtual-staging-and-unauthorized-use-of-listing-content);
  [NorthstarMLS](https://northstarmls.com/insights/guidelines-for-virtual-staging-and-ai-enhanced-listing-photos/)
- A notícia da NAR descreve, como práticas em uso, código QR que leva à foto original, registros de conformidade mostrando o que foi alterado e guarda dos
  originais. **[parte]** — [NAR](https://www.nar.realtor/news/real-estate-news/big-tech-has-a-fix-for-keeping-altered-listing-photos-more-honest)
- Os sinais de procedência da OpenAI "não incluem detalhes sobre o usuário, a organização ou o pedido" e se perdem em conversão. **[parte]** —
  [OpenAI Help](https://help.openai.com/en/articles/8912793)
- O projeto já determina: a original nunca é sobrescrita; o trabalho final nunca é apagado; material de cliente fica no Google Drive, fora do repositório
  público; o gerador e seus parâmetros estão em `docs/geradores.md`; o método aprovado tem trava por soma SHA-256 (`padroes/02-interiores-realismo/TRAVA.sha256`).

### Inferences
Ficha proposta por trabalho (pasta no Google Drive, nunca no repositório público):
1. foto original exatamente como recebida, mais data de recebimento e autorização do dono do anúncio;
2. lista de fixos do cômodo com quantidades (a mesma usada no pedido);
3. texto exato do pedido em inglês e o arquivo do cômodo (`.json`) que o gerou;
4. gerador, modelo e versão, parâmetros (tamanho, qualidade, formato), data e hora, custo em créditos;
5. arquivo de saída exatamente como baixado, sem conversão (preserva credencial, se houver);
6. comparação lado a lado e a lista de defeitos encontrados na inspeção, com o lugar de cada um;
7. se houver composição híbrida: máscaras usadas e imagem final, com o que veio da original e o que veio da IA;
8. somas SHA-256 da original, da saída e da final, para provar que os arquivos não foram trocados depois;
9. o que foi dito ao cliente sobre decoração acrescentada e a versão entregue (simples ou completa).

- Habilidade: organização de pastas. Um assistente com Python gera sozinho as somas, o lado a lado e uma ficha em texto a partir dos arquivos.
- A soma SHA-256 é sugestão por analogia com a trava que o projeto já usa; nenhuma fonte externa consultada a exige.

### Gaps
- Não encontrei norma que diga por quanto tempo guardar esses registros nem modelo oficial de ficha.
- Não pesquisei exigências da LGPD para guarda de fotos de imóveis de terceiros.

---

## Registro da pesquisa (método, consultas, material inacessível e tabela de evidências)

### Consultas feitas (25–26/12/2026, buscador com resultados dos EUA)
1. `PIE-Bench background preservation metrics PSNR LPIPS MSE SSIM structure distance`
2. `MLS rules virtual staging photo editing disclosure digitally altered images listing`
3. `OpenAI image generation C2PA metadata gpt-image removed when re-export screenshot`
4. `flambient real estate photography editing workflow window pull color cast`
5. `hallucination generative image super-resolution paper "hallucination" metric diffusion upscaler invents texture arXiv`
6. `OpenAI image generation guide input_fidelity mask edit "preserve" details gpt-image`
7. `Airbnb política fotos anúncio edição imagens enganosas precisão fotos representar com precisão`
8. `iFood regras fotos cardápio foto deve representar o prato real política de imagens parceiros inteligência artificial`
9. `Topaz Gigapixel Redefine generative model docs "creativity" alters details faithful models Standard High Fidelity difference`
10. `Adobe Lightroom Classic help Upright guided perspective correction "Enable Profile Corrections" Denoise Enhance help page`
11. `Adobe Camera Raw Denoise Enhance help "Denoise" "Super Resolution" "Raw Details" how it works artifacts helpx`
12. `image editing benchmark GPT-4o image edit fails preserve unedited regions consistency metric 2025 arXiv`
13. `C2PA Content Credentials durable watermark fingerprint metadata stripped social media platforms labels Meta "AI info" LinkedIn`
14. `Mokrzycki Tatol "Colour difference ΔE - a survey" thresholds not perceptible 1 2 3.5 5 observer`
15. `IC-Light paper "Scaling In-the-Wild Training for Diffusion-based Illumination Harmonization and Editing by Imposing Consistent Light Transport" intrinsic properties preserve albedo details`
16. `LightLab Google relighting diffusion 2025 light sources control single image; "relight" Flux Kontext; relighting model successor IC-Light 2026`
17. `DxO PureRAW DeepPRIME requires RAW files not JPEG supported formats; Lightroom Denoise JPEG support 2025 2026`

### Material inacessível ou incompleto
- Erro 403: três páginas de ajuda da Adobe (Upright, Enhance/Denoise), documentação do OpenCV em docs.opencv.org (usei o texto-fonte do tutorial no GitHub),
  reportagem do Tecnoblog sobre o iFood.
- Erro 404: artigo da Imagen AI sobre retoque de imóveis.
- PDF do artigo do PIE-Bench acima do limite de tamanho da ferramenta.
- Página do vocabulário IPTC Digital Source Type devolvida sem as definições.
- Guias da OpenAI e artigo Hallucination Score lidos só até 100 mil caracteres (mais o trecho final do guia de geração).
- A tabela de limiares de ΔE de Mokrzycki e Tatol não foi localizada; não usei esses valores.
- Fontes em português: só achei reportagens sobre o iFood; nada técnico relevante em português.

### Tabela de evidências

| Código | Afirmação | Fonte e local exato | O que demonstra | Limite ou contraponto | Confiança e motivo |
|---|---|---|---|---|---|
| E01 | Luz, cor, balanço de branco, nitidez, corte e endireitamento não contam como alteração digital; acrescentar, tirar ou mudar móveis e eletrodomésticos conta | CRMLS, "Digitally Altered Images FAQs", publicada 18/12/2025, atualizada 1/12/2026, Regra 11.5.2 / AB 723, <https://kb.crmls.org/knowledgebase/digitally-altered-images-faqs/> [parte] | Fronteira regulatória entre ajuste e alteração | Vale para um serviço de anúncios da Califórnia; "decor" só no resumo de busca do PDF | Alta para a regra; média para aplicar ao Brasil |
| E02 | Arrumar bagunça por software já é alteração; exige marca de aviso e a original ao lado | ARMLS, "Digitally Altered Media", Regra 8.23, vigência 28/5/2026, <https://armls.com/digitally-altered-media> [parte] | Remoção de objetos soltos também é alteração | A página diverge internamente sobre qual marca-d'água é obrigatória | Alta |
| E03 | É proibido esconder defeito, mudar dimensões ou acrescentar o que não existe; ambientação com bens pessoais é permitida com aviso sobre a imagem | Canopy MLS, artigo 104, Regras 1.18 e 1.18.1, atualizado 17/11/2026, <https://support.canopymls.com/kb/article/104-digital-images-virtual-staging-and-unauthorized-use-of-listing-content> [parte] | Lista do que não pode mudar | Regra local dos EUA | Alta |
| E04 | "Melhore a fotografia, não o imóvel"; perspectiva e exposição são ajustes legítimos; Artigos 2 e 12 do Código de Ética | NAR, M. D. Tracey, 12/10/2026, <https://www.nar.realtor/news/real-estate-news/big-tech-has-a-fix-for-keeping-altered-listing-photos-more-honest> [parte] | Critério ético do setor | As frases são de fornecedores citados, não do Código | Média: notícia, não norma |
| E05 | Airbnb exige que fotos representem o espaço com precisão e que se remova conteúdo alterado de forma enganosa | Airbnb, "Ground rules for home hosts", seção Listing accuracy, <https://www.airbnb.com/help/article/2895> [parte] | Regra da plataforma-alvo | Sem lista de edições permitidas; sem data | Alta para a existência; média para o alcance |
| E06 | Correções do interior ficam abaixo da camada da janela; cor igual em todos os quadros antes de misturar; ajuste global final sem cor | Fstoppers, A. Cooke, 24/3/2026, <https://fstoppers.com/education/3-step-system-accurate-interior-real-estate-colors-901073> [parte] | Ordem profissional de cor | Um profissional; pressupõe vários quadros e flash | Média |
| E07 | Lente antes de perspectiva; a correção de perspectiva corta a imagem (FORA DO MÉTODO ATUAL) | Adobe Learn, "Fix lens distortion in a photo", 11/6/2026, passos 2 a 4, <https://www.adobe.com/learn/lightroom-classic/web/fix-lens-distortion-photo> [parte]; dado do projeto em `docs/geradores.md` | Ordem e custo da correção | Recusada pelo dono em 24/12/2026 | Alta |
| E08 | No GPT Image, a máscara é orientação, não trava; detalhes podem mudar | OpenAI, "Image generation" guide, seção de edição com máscara, sem data, modelos gpt-image-2.5/2.6, <https://developers.openai.com/api/docs/guides/image-generation?mask-edit-api=image> [parte] | O gerador em uso não garante preservação | Página longa lida em parte | Alta |
| E09 | Para regiões idênticas, compor a edição sobre a original em vez de confiar no pedido | OpenAI, "GPT Image 2.6 prompting guide", parte de edições, sem data, <https://developers.openai.com/api/docs/guides/image-prompting?model=gpt-image-2.6> [parte] | O fabricante recomenda o fluxo híbrido | Conferir a redação literal | Alta |
| E10 | GPT-Image-1 obedece mais (85,00%) e preserva menos (SSIM 0,5704; PSNR 13,36) que o melhor modelo (0,9585; 26,24) | Qian et al. (Apple), GIE-Bench, arXiv 2505.11493v3, 25/7/2025, Tabela 3, <https://arxiv.org/html/2505.11493v3> [parte] | Troca medida entre obediência e preservação | Modelo antigo (1, não 2.6); edições pontuais; rótulos da tabela inconsistentes | Média |
| E11 | Modelos de preenchimento mudam a área fora da máscara; `apply_overlay` a força a ficar igual, com emenda menos natural | Hugging Face, Diffusers v0.43.0, "Inpainting", seção "Non-inpaint specific checkpoints", <https://huggingface.co/docs/diffusers/using-diffusers/inpaint> [íntegra] | Compor de volta é prática documentada | Refere-se a Stable Diffusion, não ao GPT Image | Alta |
| E12 | Difusão latente não reconstrói a imagem com exatidão | Avrahami, Fried, Lischinski, "Blended Latent Diffusion", SIGGRAPH 2023, resumo, <https://arxiv.org/abs/2206.02779> [parte] | Causa técnica da perda fora da máscara | Só o resumo foi lido | Média |
| E13 | Ampliadores generativos "adicionam detalhe novo"; para exatidão, usar os modelos core | Topaz Labs, "Generative Models" e "Core Models", sem data, <https://docs.topazlabs.com/topaz-gigapixel/enhancements/ai-models/generative-models> [parte] | O fabricante separa fiel de generativo | "Não generativo" é termo comercial | Alta para a declaração |
| E14 | Super-resolução generativa pode trocar texto e rostos; PSNR e SSIM não percebem; DINO e CLIP acompanham melhor | Ren et al. (Samsung), arXiv 2507.14367v2, 8/1/2026, seções 3 e 4.2, <https://arxiv.org/html/2507.14367v2> [parte] | Tipo de falha e cegueira das métricas clássicas | Nota de referência dada por GPT-4o | Média-alta |
| E15 | IC-Light é difusão latente condicionada a primeiro plano; a página não promete pixels iguais | lllyasviel, repositório IC-Light, README, Apache-2.0, <https://github.com/lllyasviel/IC-Light> [parte] | Reiluminação regenera a imagem | A preservação de albedo do artigo e o contraponto HumanOLAT ficaram em resumo de busca | Média |
| E16 | Testes acadêmicos medem preservação só fora da máscara, depois de alinhar | GIE-Bench (acima) [parte]; PIE-Bench, README `evaluation/evaluate.py`, <https://github.com/cure-lab/PnPInversion> [parte] | Método padrão de medir preservação | Exige máscara do que podia mudar | Alta |
| E17 | PSNR e SSIM são funções rasas que perdem nuances de percepção | Zhang et al., CVPR 2018, resumo, <https://arxiv.org/abs/1801.03924> [parte] | Limite das métricas de pixel | Só o resumo | Alta: artigo de referência |
| E18 | Métricas de pixel e recorte perdem disposição e semântica; DreamSim foca primeiro plano | Fu et al., NeurIPS 2023, resumo, <https://arxiv.org/abs/2306.09344> [parte] | Para que serve métrica semântica | Só o resumo | Média-alta |
| E19 | Alinhamento por SIFT + razão 0,7 + RANSAC 5,0; mais de 10 casamentos no exemplo | OpenCV 4.x, tutorial "Feature Matching + Homography", <https://raw.githubusercontent.com/opencv/opencv/4.x/doc/py_tutorials/py_feature2d/py_feature_homography/py_feature_homography.markdown> [parte] | Receita reproduzível | Valores de exemplo, não limites validados | Alta para a receita |
| E20 | Transferir só luz e cor de baixa frequência preserva o detalhe original (SSIM 0,998 × 0,869) | Teste próprio, 26/12/2026, entrada `docs/testes/2026-12-23-r6-1-areia.jpg`, roteiro descrito na pergunta 3 | Viabilidade do híbrido em Python | Uma imagem, deformação sintética e global | Baixa-média |
| E21 | Mapa automático de bordas achou o objeto alterado, perdeu o objeto novo e deu 3 falsos alarmes em 5 | Mesmo teste próprio | Mapa orienta, não decide | Um caso sintético | Baixa-média |
| E22 | ΔE*ab ≈ 2,3 é diferença apenas perceptível; impressão tolera 2 a 5 | Wikipedia, "Color difference", citando Sharma (2003) e X-Rite, <https://en.wikipedia.org/wiki/Color_difference> [parte] | Ordem de grandeza para cor | Fonte secundária; amostras lado a lado, não fotos | Média |
| E23 | Imagens da OpenAI levam C2PA e SynthID; o sinal não diz se houve edição nem guarda o pedido; some em captura ou conversão | OpenAI Help, artigo 8912793, "atualizado há 14 dias" em 25/12/2026, <https://help.openai.com/en/articles/8912793> [parte] | Alcance e fragilidade da procedência | Cobertura varia por caminho de exportação; OpenArt não verificado | Alta |
| E24 | Metadado C2PA pode ser removido; credencial durável usa marca-d'água ou impressão digital | C2PA, FAQs, 2/9/2025, <https://c2pa.org/faqs/> [parte] | Fragilidade reconhecida pelo padrão | FAQ, não a especificação | Alta |
| E25 | Plataformas leem sinais diferentes: Instagram lê IPTC, LinkedIn lê C2PA | IPTC, 18/3/2026, sobre estudo da Indicator, <https://iptc.org/news/ai-disclosure-on-social-media-a-work-in-progress/> [parte] | Rótulo automático é inconsistente | Não cobre Airbnb nem iFood | Média |
| E26 | iFood aceita imagem melhorada ou gerada por IA só se representar de forma coerente o produto entregue | Tecnoblog, <https://tecnoblog.net/noticias/ifood-ate-libera-ia-em-fotos-de-cardapios-mas-recomenda-cautela/> [resumo de busca; 403] | Regra de resultado para cardápio | Não li a reportagem nem os Termos do iFood | Baixa |
| E27 | Erros reais do gerador em uso: contagem, forma de pés, azulejo, janela, texto inventado, prumo | Projeto, `docs/geradores.md`, seções de 24/12/2026 | Base das regiões do protocolo manual | Uma amostra por pedido | Média |

### Roteiro do teste próprio (para repetição)
Python 3.13, OpenCV 5.1.0, scikit-image 0.26.0. Passos: ler a imagem; criar a saída simulada (`cv2.getPerspectiveTransform` com cantos deslocados em
(6,4), (−3,7), (−8,−5), (5,−6); `cv2.GaussianBlur` sigma 1,2; ganho por canal BGR 0,97/1,05/1,12 mais 10; espelhar um quadrado de 110 px em 30% da largura e
55% da altura; círculo de raio 45 em 75% e 70%); `cv2.SIFT_create(4000)`, `BFMatcher().knnMatch(k=2)`, razão 0,7, `cv2.findHomography(..., cv2.RANSAC, 5.0)`;
`cv2.warpPerspective` da saída para a original; `structural_similarity(..., data_range=255, full=True)`; bordas por `cv2.Canny(50,150)` dilatadas 5×5,
coincidência (interseção sobre união) em blocos de 64 px; `deltaE_ciede2000` sobre `rgb2lab`; híbrido em Lab com `GaussianBlur` sigma 25; detalhe fino
comparado por SSIM do passa-alta (imagem menos borrão sigma 3). O roteiro foi executado em pasta temporária e não foi gravado no repositório.
