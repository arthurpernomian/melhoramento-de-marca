# Reenquadrar a partir de UMA foto (A) e ângulos de câmera em foto de comida para delivery (B)

Notas de pesquisa. Consultas feitas em 25 e 26/12/2026 (UTC). Todas as páginas de política foram lidas nessa data; política muda, conferir de novo antes de usar.
Convenção de leitura usada em cada fonte: **[integral]** li o trecho inteiro da página ou seção; **[parcial]** li só as passagens citadas; **[resumo]** só o resumo (abstract); **[trecho de busca]** só o trecho devolvido pelo buscador, a página não abriu.
Termos originais em inglês ficam entre parênteses.

---

## A1. Geometria: o que corte, rotação e homografia mudam, e por que mover a câmera exige informação que a foto não tem

### Takeaway
A perspectiva (tamanho relativo e sobreposição entre objetos próximos e distantes) depende só da posição da câmera; corte, rotação, correção de verticais e correção de lente reorganizam pixels que já existem e nunca mudam essa relação. Mudar a posição da câmera revela superfícies que estavam escondidas e desloca objetos entre si conforme a profundidade (paralaxe), dados que uma única foto não registrou.

### Cited Findings
- "linear perspective changes are caused by distance, not by the lens per se – two shots of the same scene from the same distance will exhibit identical perspective geometry, regardless of lens used." [parcial] — [Wikipedia, "Perspective distortion (photography)"](https://en.wikipedia.org/wiki/Perspective_distortion)
- Corte equivale a lente mais longa na mesma posição: se fotos feitas com grande-angular e lente normal "were cropped to contain the same scene as the photo made with the telephoto lens, then the image content would be exactly the same. The apparent difference in proportions results solely from the content added around the edges of the frame". [parcial] — [Wikipedia, "Perspective distortion (photography)"](https://en.wikipedia.org/wiki/Perspective_distortion)
- Uma homografia (homography) "relates the transformation between two planes" e vale em três casos: "a planar surface and the image plane", "a planar surface viewed by two camera positions" e "a rotating camera around its axis of projection, equivalent to consider that the points are on a plane at infinity". Usos listados: "Perspective removal / correction" e "Panorama stitching". [parcial] — [OpenCV 4.x, tutorial "Basic concepts of the homography explained with code"](https://docs.opencv.org/4.x/d9/dab/tutorial_homography.html)
- "any two images of the same planar surface in space are related by a homography (assuming a pinhole camera model)"; a matriz é H = R − t·nᵀ/d, onde t é a translação da câmera, n a normal do plano e d a distância ao plano. Ou seja: quando há translação (t ≠ 0), a transformação depende de qual plano se escolhe. [parcial] — [Wikipedia, "Homography (computer vision)"](https://en.wikipedia.org/wiki/Homography_(computer_vision))
- Linhas convergentes: "parallel lines, when photographed at an angle, are transformed into converging lines"; o módulo corrige "by warping the image in such a way that the lines in question become parallel to the image frame", em vertical, horizontal ou ambos. [parcial] — [darktable user manual, "rotate and perspective"](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/rotate-perspective/)
- "Perspective distortion occurs in photographs when the film plane is not parallel to lines that are required to be parallel in the photo." Fotógrafo profissional controla isso na captura, deslocando a lente paralela ao filme (lente shift, "perspective control lens"). [parcial] — [Wikipedia, "Perspective control"](https://en.wikipedia.org/wiki/Perspective_control)
- Custo da correção digital de verticais: esticar o topo "introduces vertical distortion – objects appear squat (vertically compressed, horizontally extended) – unless the vertical dimension is also stretched. This effect is minor for small angles". Atenção: parte desse parágrafo da Wikipedia está marcada "[citation needed]". [parcial] — [Wikipedia, "Perspective control"](https://en.wikipedia.org/wiki/Perspective_control)
- Depois da distorção sobram áreas vazias nas bordas; o "Constrain Crop" do Lightroom corta a foto para eliminá-las. [trecho de busca; a página da Adobe devolveu erro 403] — [Adobe, "Correct distorted perspective in photos using Upright"](https://helpx.adobe.com/lightroom-classic/help/guided-upright-perspective-correction.html)
- O fabricante de um programa dedicado avisa: "The geometry corrections offered by DxO ViewPoint may result in significant cropping of your images." [parcial, só a página inicial do manual] — [DxO ViewPoint, guia do usuário](https://userguides.dxo.com/viewpoint/en/volume-deformation-correction/)
- Em síntese de nova vista, o que fica visível ao mover a câmera precisa ser "plausibly inpainted" (preenchido de forma plausível): o conjunto de teste ViewMatch define amostras corretas como as que "preserve visible regions from the source and plausibly inpainted occluded parts". [parcial] — [Stern, Sobol, Litany, "Appreciate the View", arXiv:2511.12675, 16/11/2025](https://arxiv.org/html/2511.12675)

### Inferences
- **Corte (crop):** muda o campo de visão e a distância focal aparente; não muda perspectiva. Cálculo próprio: cortar para a fração k da largura multiplica a focal equivalente por 1/k e deixa k² dos pixels. Exemplo: câmera principal de celular com cerca de 24 mm equivalentes (suposição, não medida) cortada a 50% da largura vira "48 mm" e fica com 25% dos pixels (12 MP → 3 MP). É a forma mais segura de "outra perspectiva": parece foto de lente mais fechada, e todo objeto continua idêntico.
- **Rotação / nivelar horizonte:** rotação no plano da imagem; só perde os cantos.
- **Correção de verticais (keystone, Upright):** é uma homografia. Pelo caso "rotating camera" do OpenCV, equivale a girar a câmera virtualmente sem tirá-la do lugar e reprojetar; o resultado imita o que uma lente shift registraria daquele mesmo ponto. Não cria conteúdo. Custos: perda de área nas bordas, reamostragem (pixels esticados perdem nitidez) e proporção dos objetos alterada se o ângulo for grande e a altura não for compensada.
- **O que a homografia não faz:** simular deslocamento da câmera. Com translação, a fórmula depende do plano (n, d); a transformação certa para a parede do fundo é errada para a cama que está mais perto. Aplicar uma só à foto inteira deforma tudo que está fora do plano escolhido.
- **Mover a câmera** (mais alto, mais baixo, para o lado, para trás, outro canto do cômodo) exige: (1) profundidade de cada ponto, que a foto não traz; (2) conteúdo das áreas antes encobertas (lateral de um móvel, chão atrás da cama), que a foto nunca registrou. Qualquer ferramenta que entregue isso está estimando o primeiro e inventando o segundo.
- **Ir "mais aberto" que o original** também exige conteúdo que não existe na foto (ver A3).

### Gaps
- Não abri a documentação oficial da Adobe (erro 403 em duas tentativas) nem o capítulo do manual da DxO sobre deformação de volume; as afirmações sobre "Constrain Crop" vêm de trecho de busca.
- Não achei medição publicada de quanta nitidez se perde por grau de correção de verticais em foto de celular. Seria preciso teste próprio (corrigir a mesma foto em 5°, 10°, 15° e medir).
- A referência-padrão de geometria (Hartley e Zisserman, *Multiple View Geometry*) é citada pelo tutorial do OpenCV, mas não foi aberta.

---

## A2. Síntese de nova vista com uma só imagem e edição por IA com "controle de câmera" (2025–2026)

### Takeaway
Os modelos que "mudam o ângulo da câmera" geram uma imagem nova condicionada à original: nada é preservado pixel a pixel e as áreas encobertas são inventadas. A avaliação geométrica mais direta que encontrei (SpatialEdit-Bench, abril de 2026) mostra editores de uso geral errando muito a pose pedida, e o teste de realismo físico (PICABench, outubro de 2025) conclui que a edição ainda está longe de acertar sombras, reflexos e brilhos.

### Cited Findings
- Zero-1-to-3: "a framework for changing the camera viewpoint of an object given just a single RGB image", num cenário que os autores chamam de "under-constrained" (subdeterminado); aprende o controle de câmera em "a synthetic dataset". Foco em objeto isolado. [resumo] — [Liu et al., arXiv:2303.11328, 20/03/2023](https://arxiv.org/abs/2303.11328)
- ZeroNVS estende para cenas: os métodos anteriores "are designed for single objects with masked backgrounds"; cenas reais trazem "depth-scale ambiguity" (ambiguidade de escala de profundidade). [resumo] — [Sargent et al., arXiv:2310.17994, CVPR 2024](https://arxiv.org/abs/2310.17994)
- CAT3D: "Given any number of input images and a set of target novel viewpoints, our model generates highly consistent novel views of a scene" por um "multi-view diffusion model". As vistas são geradas, não recuperadas. [resumo] — [Gao et al., arXiv:2405.10314, 16/05/2024](https://arxiv.org/abs/2405.10314)
- Stable Virtual Camera (Seva), limitações declaradas pelos autores: "input images featuring humans, animals, or dynamic textures (e.g., water surfaces) typically lead to degraded outputs. Additionally, highly ambiguous scenes or complex camera trajectories pose challenges [...] Similar issues arise for extremely irregularly shaped objects or when target viewpoints significantly diverge from the provided input viewpoints." [parcial: resumo, seção 4 e apêndice A] — [Zhou et al., arXiv:2503.14489v2, 01/04/2025](https://arxiv.org/html/2503.14489v2)
- Mesma fonte, sobre entrada única em cenas de imóveis: "for small-viewpoint set NVS on the RealEstate10K dataset, Seva underperforms when in the single-view regime (i.e., P=1). This issue arises from scale ambiguity"; os autores precisaram testar várias escalas e escolher a melhor por cena. [parcial] — [Zhou et al., arXiv:2503.14489v2](https://arxiv.org/html/2503.14489v2)
- Editores de instrução erram a geometria: "strong general-purpose instruction-based editors often excel at semantic edits, but frequently miss metric or viewpoint intent – e.g., 'rotate the camera 90° to the right' [...] – yielding outputs that look plausible but are spatially incorrect." [parcial] — [Xiao et al., "SpatialEdit: Benchmarking Fine-Grained Image Spatial Editing", arXiv:2604.04911v2, 08/04/2026](https://arxiv.org/html/2604.04911)
- Tabela 2 do mesmo artigo, erro de ponto de vista (Viewpoint Error, menor é melhor) e erro de enquadramento (Framing Error): Nano-Banana 0,845 e 0,708; Seedream4 0,839 e 0,701; QwenImageEdit 0,922 e 0,692; LongCatImage-Edit 0,802 e 0,684; modelos de vídeo Kling-V2.5 1,051 e 0,733, ViduQ2-Turbo 1,022 e 0,771; o modelo dos próprios autores, 0,243 e 0,527. O erro de translação é a distância entre a câmera obtida e a pedida, dividida pela distância entre a câmera pedida e a original. [parcial] — [Xiao et al., arXiv:2604.04911v2, Tabela 2 e seção 3.4](https://arxiv.org/html/2604.04911)
- Mesmo o melhor modelo ainda mostra, nos concorrentes, "distortions (e.g., texture stretching, boundary drift, and hallucinations)"; nas edições de objeto, "Competing methods often leave artifacts or alter the background". [parcial] — [Xiao et al., arXiv:2604.04911v2, seção 5.4](https://arxiv.org/html/2604.04911)
- Juiz automático por modelo de linguagem é pouco confiável para câmera: correlação de Spearman com a variação real de pose de 0,932 para a métrica geométrica (VE), 0,659 para a de enquadramento (FE) e 0,445 para GPT-4.1 como avaliador. [parcial] — [Xiao et al., arXiv:2604.04911v2, Tabela 4](https://arxiv.org/html/2604.04911)
- Métricas usuais enganam: "Standard metrics, such as pixel-wise similarity and distribution-based measures, often mis-rank incorrect results"; métricas de consistência são "unreliable for large viewpoint changes where overlap is minimal or absent". [parcial] — [Stern, Sobol, Litany, arXiv:2511.12675, 16/11/2025](https://arxiv.org/html/2511.12675)
- Realismo físico: "We are still far from physically realistic image editing. [...] All open-source models score below 60 on the benchmark, and only the closed-source models—GPT-Image-1 and Seedream 4.0—slightly exceed this threshold." [parcial] — [Pu et al., "PICABench", arXiv:2510.17681v2, 21/10/2025, seção 4.2](https://arxiv.org/html/2510.17681v2)
- LoRA de múltiplos ângulos para Qwen-Image-Edit-2511: 96 poses (4 elevações de −30° a 60° × 8 azimutes de 45° em 45° × 3 distâncias), treinada em "3000+ Gaussian Splatting renders", descritos como "Synthetic 3D renders with precise camera control". A ficha não tem seção de limitações nem teste independente; "Extensively Tested" é texto do próprio autor. Sem data de lançamento na página. [parcial, via resumo automático da página] — [fal, ficha do modelo no Hugging Face](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA)
- FLUX.1 Kontext, limitações declaradas: "Excessive multi-turn editing can introduce visual artifacts that degrade image quality [...] The model occasionally fails to follow instructions accurately, ignoring specific prompt requirements." O artigo também reconhece no estado da arte "noticeable visual drift: characters lose identity and objects lose defining features with each edit". [parcial] — [Black Forest Labs, arXiv:2506.15742, seções 4.3 e 5](https://arxiv.org/html/2506.15742)
- Documentação da OpenAI para os modelos GPT Image (a página cita GPT-Image-2.6 Sunburst e Flare), seção "Limitations": "Consistency: While capable of producing consistent imagery, the model may occasionally struggle to maintain visual consistency for recurring characters or brand elements across multiple generations. Composition Control: Despite improved instruction following, the model may have difficulty placing elements precisely in structured or layout-sensitive compositions." A página não fala em controle de câmera nem em mudança de ponto de vista. [parcial] — [OpenAI, guia "Image generation"](https://platform.openai.com/docs/guides/image-generation)

### Inferences
- Leitura dos números do SpatialEdit-Bench: pela fórmula de translação, um modelo que não movesse a câmera teria erro 1,0. Os editores gerais ficaram entre 0,80 e 0,92, ou seja, perto de "quase não foi para onde se pediu". Ressalva: não li como os erros de translação e de rotação são combinados no número final.
- Modos de falha documentados, juntando as fontes: pose errada apesar de imagem plausível; textura esticada; contorno que escorrega (boundary drift); conteúdo inventado; fundo alterado; perda de características dos objetos; reflexos e brilhos fisicamente errados; pior resultado quando o ponto de vista se afasta muito do original e quando há pessoas, animais ou água.
- Para o gerador em uso no projeto (GPT Image 2.6 via OpenArt) não achei nenhuma avaliação de fidelidade em mudança de ponto de vista. A documentação do fabricante admite falha de consistência e de controle de composição. Portanto, a alegação "muda o ângulo e preserva os objetos" não tem evidência publicada para esse modelo; só teste próprio responde.
- Conflito direto com as regras do projeto: mudança de ponto de vista por IA é, por construção, refazer a imagem inteira. Isso bate de frente com "a IA não refaz a imagem inteira" e com "objetos originais preservados".

### Gaps
- Nenhum teste independente da LoRA de múltiplos ângulos, nem números de fidelidade de conteúdo (quantos objetos mudam de forma, cor ou quantidade) em fotos de interiores.
- Nenhuma avaliação de GPT Image 2.x em edição de câmera: a Tabela 2 do SpatialEdit não inclui esse modelo.
- O SpatialEdit-Bench foi criado pelos autores do modelo que vence a tabela (conflito de interesse); não achei replicação.
- A ficha do Stable Virtual Camera no Hugging Face pede login (erro 401); usei o artigo.
- Não li os artigos de Zero-1-to-3, ZeroNVS e CAT3D além do resumo.

---

## A3. Estender o quadro (outpainting) e correção de grande-angular

### Takeaway
Estender o quadro cria, por definição, partes do cômodo ou da mesa que a foto não registrou; num anúncio isso é afirmar algo sobre o imóvel sem ter a prova. A correção de grande-angular é operação de pixels, mas há uma troca inevitável entre linhas retas e formas naturais nas bordas, além de perda de área.

### Cited Findings
- Generative Expand da Adobe estende a tela e preenche a área com conteúdo gerado; com o campo de texto vazio, o preenchimento é feito a partir dos pixels vizinhos. [trecho de busca; páginas da Adobe devolveram 403] — [Adobe, "Expand images with generative AI"](https://helpx.adobe.com/photoshop/web/edit-images/retouch/expand-images-with-generative-ai.html)
- Regra da Airbnb que alcança conteúdo acrescentado: remoção se a tecnologia foi usada para "add amenities or attributes that are not part of a listing, or otherwise misrepresent the listing" (citação completa em A5). [integral, seção "Listing accuracy"] — [Airbnb, "Ground rules for home hosts"](https://www.airbnb.com/help/article/2895)
- Lente retilínea em ângulo muito aberto: "the rectilinear perspective will cause objects to appear increasingly stretched and enlarged as they near the edge of the frame." [parcial] — [Wikipedia, "Rectilinear lens"](https://en.wikipedia.org/wiki/Rectilinear_lens)
- Em celular: "a wider field-of-view (FOV) introduces a stronger perspective distortion. Most notably, faces are stretched, squished, and skewed"; "trivial manipulations can introduce other kinds of distortions". A solução proposta é uma malha de deformação que "locally adapts to the stereographic projection on facial regions, and seamlessly evolves to the perspective projection over the background", testada "from 70° to 120°". [resumo e página do projeto] — [Shih, Lai, Liang, "Distortion-Free Wide-Angle Portraits on Camera Phones", SIGGRAPH 2019](https://people.csail.mit.edu/yichangshih/wide_angle_portrait/)
- DxO ViewPoint tem ferramenta própria para "volume deformation" (objetos deformados perto da borda em grande-angular), com modo horizontal/vertical e modo diagonal. [trecho de busca: Wikipedia e resenha citadas pelo buscador] — [Wikipedia, "DxO ViewPoint"](https://en.wikipedia.org/wiki/DxO_ViewPoint)
- Aviso do fabricante sobre o custo: "may result in significant cropping of your images". [parcial] — [DxO ViewPoint, guia do usuário](https://userguides.dxo.com/viewpoint/en/volume-deformation-correction/)
- A lei da Califórnia sobre fotos de imóveis à venda trata como alteração a divulgar o que acrescenta, remove ou muda elementos, inclusive "views through windows, and neighboring properties" (texto em A5). [parcial, via reprodução do texto legal] — [Open Homes, reprodução da Seção 10140.8](https://www.open-homes.com/blog/what-you-need-to-know-about-ab-723-digitally-altered-photo-disclosure/)

### Inferences
- O que o outpainting inventa num cômodo: continuação de piso, parede e teto, e portanto tamanho aparente do ambiente; pode inventar janela, porta, tomada, móvel ou vista. Mesmo quando só "continua a parede", passa a mostrar metragem e limites que ninguém fotografou. Pela regra da Airbnb, isso entra em "attributes that are not part of a listing" se não corresponder ao real. Não achei regra da Airbnb que cite outpainting pelo nome; a conclusão é minha leitura do texto.
- Em comida: estender o quadro inventa mesa, fundo e pode inventar acompanhamento ou borda de prato. Fundo liso estendido é o caso de menor risco; qualquer alimento gerado muda o que o cliente espera receber.
- Deformação de volume (em inglês às vezes "volume anamorphosis"): não dá para ter ao mesmo tempo todas as retas retas e todos os objetos da borda com forma natural numa projeção muito aberta. A correção troca uma coisa pela outra (curva um pouco as retas ou comprime a borda) e corta área. A saída sem custo de fidelidade é cortar a faixa da borda onde o esticado aparece.
- Correção de distorção de lente (barril/almofada) por perfil é operação de pixels, reversível em princípio; o custo é corte leve e reamostragem.

### Gaps
- Não li a documentação oficial de Generative Expand nem o capítulo da DxO; ambos ficam como trecho de busca.
- O artigo clássico sobre projeções para grande-angular (Carroll, Agrawala, Agarwala, SIGGRAPH 2009) não abriu (403) e não foi lido; cito só para o revisor localizar.
- Não achei regra de plataforma brasileira de imóveis sobre áreas geradas. Não pesquisei Booking nem portais de venda.

---

## A4. Critério prático: o que preserva todo objeto e o que regenera a imagem. Até onde vai o pedido de "perspectivas diferentes"

### Takeaway
Só operações de pixels garantem que todo objeto original permaneça: corte, rotação, nivelamento, correção de verticais, correção de lente. Elas mudam enquadramento e linhas, o que já produz fotos com leitura bem diferente, mas não mudam o lugar da câmera. Ponto de vista realmente novo a partir de uma única foto só existe por geração, com objetos refeitos e áreas inventadas; o caminho fiel é ter mais fotos reais.

### Cited Findings
- Base geométrica: mesma posição de câmera dá a mesma perspectiva, e corte reproduz lente mais longa. — [Wikipedia, "Perspective distortion (photography)"](https://en.wikipedia.org/wiki/Perspective_distortion)
- Correção de linhas convergentes é deformação da imagem existente. — [darktable user manual](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/rotate-perspective/)
- Nova vista exige preencher partes encobertas. — [arXiv:2511.12675](https://arxiv.org/html/2511.12675)
- Editores gerais erram a pose pedida e alteram fundo e objetos. — [arXiv:2604.04911v2](https://arxiv.org/html/2604.04911)
- Linha usada por uma lei recente para separar ajuste de alteração: não é "digitally altered image" a imagem em que "only lighting, sharpening, white balance, color correction, angle, straightening, cropping, exposure, or other common photo editing adjustments are made that do not change the representation of the real property". — [Open Homes, reprodução da Seção 10140.8(b)(2)](https://www.open-homes.com/blog/what-you-need-to-know-about-ab-723-digitally-altered-photo-disclosure/)
- Plataformas de comida rejeitam deformação: "Avoid stretching images to force the ratio"; fotos não devem parecer "blurry, pixelated, or stretched". — [DoorDash, "Why Your DoorDash Menu Photos Were Rejected"](https://help.doordash.com/en-us/merchants/article/common-photo-issues-explained)

### Inferences
Tabela de decisão (síntese minha a partir das fontes acima):

| Operação | Tipo | Objetos originais | O que muda na geometria | O que se perde | Risco para a verdade do lugar |
|---|---|---|---|---|---|
| Corte (crop) | pixels | idênticos | campo de visão, focal aparente, formato | resolução (k²) | nenhum, salvo cortar fora algo essencial que o hóspede precisaria ver |
| Rotação, nivelar | pixels | idênticos | horizonte | cantos | nenhum |
| Correção de verticais/horizontais (keystone, Upright) | pixels (homografia) | os mesmos, reamostrados | linhas paralelas; imita câmera nivelada ou lente shift no mesmo ponto | bordas, nitidez nas áreas esticadas; proporção se exagerar | baixo; cuidado para o pé-direito não parecer maior |
| Correção de distorção de lente | pixels | os mesmos, reamostrados | retas voltam a ser retas | borda fina | nenhum |
| Correção de volume na borda de grande-angular | pixels (deformação local) | os mesmos, com forma alterada | forma dos objetos da borda | borda; retas podem curvar | baixo, se conferida contra o objeto real |
| Giro virtual pequeno (pan/tilt por homografia) + corte | pixels | os mesmos, reamostrados | como se a câmera girasse no lugar | muita borda | baixo |
| Estender o quadro (outpainting) | geração parcial | originais intactos no miolo | nada no miolo | nada | alto em imóvel: o que foi acrescentado é inventado |
| "Novo ponto de vista" por IA | geração total | refeitos, sem garantia | tudo | textura, proporção, detalhes | alto: áreas encobertas inventadas, pose incerta |

- **Resposta honesta ao pedido do dono ("perspectivas diferentes sem alterar os objetos originais"):**
  1. *Alcançável com fidelidade total:* variações de enquadramento. De uma foto aberta saem, por exemplo, um plano geral nivelado com verticais retas, um plano médio (corte de "lente normal") e um detalhe. A leitura muda bastante (mais sóbria, mais "arquitetura", mais íntima), e nada foi criado.
  2. *Alcançável só com geração:* câmera mais baixa ou mais alta, deslocada para o lado, mais para trás, ou vista de outro canto. Aqui os objetos deixam de ser os originais: são redesenhados parecidos, e o que estava escondido é inventado. Isso contraria três regras fixas do projeto (fiel ao lugar, objetos preservados, IA não refaz a imagem inteira).
  3. *Meio-termo possível:* deslocamento muito pequeno, em que quase nada fica descoberto. O erro tende a ser menor, mas continua sendo geração e continua sem medição publicada para o gerador em uso.
- **Caminho que resolve de verdade:** pedir ao cliente mais fotos do mesmo cômodo ou prato, de outras posições (um roteiro curto de captura: canto oposto, altura do peito, câmera nivelada). Cada ponto de vista real vira base de edição dentro das regras.
- **Teste de aceitação sugerido para qualquer saída gerada:** sobrepor à original e conferir contagem e posição de objetos fixos (janelas, portas, tomadas, luminárias, puxadores), proporção do cômodo e textura de piso e bancada. Se algo fixo mudou, a imagem não serve para anúncio.

### Gaps
- Não há, nas fontes que li, um limite numérico (em graus ou centímetros) abaixo do qual a mudança de ponto de vista por IA seja segura. É hipótese a testar.
- A tabela acima é síntese minha; nenhuma fonte única a apresenta dessa forma.

---

## A5. Regras que se aplicam: Airbnb, iFood e outras plataformas, Código de Defesa do Consumidor

### Takeaway
A Airbnb manda remover conteúdo em que IA ou edição digital esconda defeito, acrescente atributo ou deturpe o anúncio. O iFood permite imagem melhorada ou gerada por IA somente se for coerente com o produto entregue e, no guia de 2026, pede aviso de imagem ilustrativa na descrição. O CDC proíbe publicidade capaz de induzir a erro e põe o ônus da prova em quem patrocina.

### Cited Findings
**Airbnb** (páginas sem data de atualização visível; rodapé "© 2026 Airbnb, Inc."; lidas em 25/12/2026)
- "Property: The place provided should be the one that was booked, and the photos and description on the listing page should accurately represent the space provided (with some minor differences allowed for hotel-like representative inventory). Any content that misrepresents the listing or misleads guests violates this policy. We will ask hosts to remove content if AI or other digital technology has been used to edit flaws, hide damage, add amenities or attributes that are not part of a listing, or otherwise misrepresent the listing." [integral, seção "Listing accuracy"] — [Airbnb Help Center, "Ground rules for home hosts", artigo 2895](https://www.airbnb.com/help/article/2895)
- Mesma página: a página do anúncio deve "accurately describe the home and reflect the features and amenities that will be available at the listing from check-in to checkout". [integral] — [Airbnb, artigo 2895](https://www.airbnb.com/help/article/2895)
- A política de conteúdo vale para "any written, photographic, audio, video, or other content, including any content generated or edited using AI", e inclui "Photos and videos, as well as imagery depicted within photos and videos". [parcial] — [Airbnb Help Center, "Airbnb's Content Policy", artigo 546](https://www.airbnb.com/help/article/546)

**iFood**
- Guia oficial, seção "Foto real vs foto gerada por IA: o que o iFood orienta?": "a orientação oficial do iFood é clara: fotos reais vendem mais e são a recomendação central da plataforma. [...] Embora o uso de IA seja permitido, o iFood exige que o estabelecimento informe explicitamente na descrição que se trata de uma imagem ilustrativa, e não do produto real." E nas perguntas frequentes: "Pode, mas não é recomendado. O iFood permite o uso de imagens de IA desde que marcadas como ilustrativas." [integral] — [iFood, Blog iFood para Parceiros, "Como tirar fotos de comida para o iFood: guia completo com celular", publicado em 20/05/2026, atualizado em 21/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/)
- Mesma página, sobre edição: "A edição não deve ser usada para disfarçar a foto, mas sim para corrigir pequenos ajustes que a câmera não captou com total precisão." Ajustes aceitos: brilho, contraste, saturação ("no máximo 10% para mais ou menos"), nitidez e corte. A evitar: "Filtros prontos e muito intensos", "Cores exageradas". [integral] — [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/)
- Nota do iFood à imprensa: "o iFood diz que orienta seus parceiros a utilizar imagens melhoradas ou geradas por inteligência artificial somente se representarem de forma coerente o produto que será entregue." A plataforma disse ter atualizado a política de uso de imagens; "As denúncias são apuradas e as sanções aos estabelecimentos podem variar de advertência à exclusão da plataforma, conforme a gravidade do caso". [integral; texto assinado "Por Redação", origem da apuração não identificada] — [TNH1, "Imagens de refeições feitas com IA no iFood irritam consumidores", 25/06/2025](https://www.tnh1.com.br/noticia/nid/imagens-de-refeicoes-feitas-com-ia-no-ifood-irritam-consumidores/)
- Mesma reportagem: segundo Procon-SP e Idec, o uso de IA não é proibido, "mas a imagem deve ser fiel ao produto vendido e deixar claro que é 'meramente ilustrativa'". Advogado do Idec, Igor Marchetti: "A empresa que utiliza essa tecnologia para divulgação precisa entender que está assumindo um risco de frustração e que o seu produto pode configurar como uma propaganda enganosa em caso de dissonância entre a imagem e o que é entregue". [integral] — [TNH1, 25/06/2025](https://www.tnh1.com.br/noticia/nid/imagens-de-refeicoes-feitas-com-ia-no-ifood-irritam-consumidores/)
- Texto anterior do mesmo blog: "Não vale a pena criar fotos de comida com inteligência artificial, porque o resultado não fica real." [parcial] — [iFood, Blog para Parceiros, "15 dicas para tirar fotos de comida com o celular", autor Betto Auge, 11/07/2025](https://blog-parceiros.ifood.com.br/foto-de-comida/)

**Outras plataformas de delivery (não operam as regras do iFood; servem de comparação)**
- Deliveroo: "AI-generated images are not permitted on Deliveroo. Please only upload authentic images of the food or products you sell." Entre os motivos de rejeição: "obvious signs of image editing". [integral; página datada de 02/09/2026] — [Deliveroo, "How to upload your own photos in Menu Manager"](https://help.deliveroo.com/en/articles/3295699-sending-in-your-own-images-as-a-restaurant)
- DoorDash: "The photo must show exactly what is included with the menu item. The portion size must be clear and realistic. Images must reflect the actual item served, not an idealized or generic version." [integral; sem data na página] — [DoorDash, "Why Your DoorDash Menu Photos Were Rejected (and How to Fix Them)"](https://help.doordash.com/en-us/merchants/article/common-photo-issues-explained)
- DoorDash descreve a própria câmera com IA como algo que melhora "lighting and backgrounds without changing how the food looks". [parcial; texto de 21/12/2026] — [DoorDash, blog para comerciantes, "restaurant menu photography"](https://merchants.doordash.com/en-us/blog/restaurant-menu-photography)
- Uber Eats: a foto do item deve "Representar corretamente um dos itens do seu cardápio"; não pode "Conter qualquer texto/palavra". [integral; sem data] — [Uber, "Diretrizes para fotos do catálogo de cardápios enviados pelo estabelecimento"](https://help.uber.com/pt-BR/merchants-and-restaurants/article/diretrizes-sobre-fotografias?nodeId=6985355b-0426-4523-94f2-89bb9b0566e9)

**Código de Defesa do Consumidor, Lei 8.078/1990** (texto compilado no Planalto, lido em 25/12/2026) — [planalto.gov.br](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) [integral nos artigos citados]
- Art. 30: "Toda informação ou publicidade, suficientemente precisa, veiculada por qualquer forma ou meio de comunicação com relação a produtos e serviços oferecidos ou apresentados, obriga o fornecedor que a fizer veicular ou dela se utilizar e integra o contrato que vier a ser celebrado."
- Art. 35: se o fornecedor recusar cumprimento à oferta, o consumidor pode "I - exigir o cumprimento forçado da obrigação, nos termos da oferta, apresentação ou publicidade; II - aceitar outro produto ou prestação de serviço equivalente; III - rescindir o contrato, com direito à restituição de quantia eventualmente antecipada, monetariamente atualizada, e a perdas e danos."
- Art. 36: "A publicidade deve ser veiculada de tal forma que o consumidor, fácil e imediatamente, a identifique como tal. Parágrafo único. O fornecedor, na publicidade de seus produtos ou serviços, manterá, em seu poder, para informação dos legítimos interessados, os dados fáticos, técnicos e científicos que dão sustentação à mensagem."
- Art. 37: "É proibida toda publicidade enganosa ou abusiva. § 1° É enganosa qualquer modalidade de informação ou comunicação de caráter publicitário, inteira ou parcialmente falsa, ou, por qualquer outro modo, mesmo por omissão, capaz de induzir em erro o consumidor a respeito da natureza, características, qualidade, quantidade, propriedades, origem, preço e quaisquer outros dados sobre produtos e serviços. [...] § 3° Para os efeitos deste código, a publicidade é enganosa por omissão quando deixar de informar sobre dado essencial do produto ou serviço."
- Art. 38: "O ônus da prova da veracidade e correção da informação ou comunicação publicitária cabe a quem as patrocina."
- Art. 66: "Fazer afirmação falsa ou enganosa, ou omitir informação relevante sobre a natureza, característica, qualidade, quantidade, segurança, desempenho, durabilidade, preço ou garantia de produtos ou serviços: Pena - Detenção de três meses a um ano e multa. § 1º Incorrerá nas mesmas penas quem patrocinar a oferta. § 2º Se o crime é culposo; Pena Detenção de um a seis meses ou multa."
- Art. 67: "Fazer ou promover publicidade que sabe ou deveria saber ser enganosa ou abusiva: Pena Detenção de três meses a um ano e multa."
- Art. 68: "Fazer ou promover publicidade que sabe ou deveria saber ser capaz de induzir o consumidor a se comportar de forma prejudicial ou perigosa a sua saúde ou segurança: Pena - Detenção de seis meses a dois anos e multa".
- Art. 69: "Deixar de organizar dados fáticos, técnicos e científicos que dão base à publicidade: Pena Detenção de um a seis meses ou multa."
- Conar, citado de segunda mão pela reportagem: anúncios "não devem conter informações de texto ou apresentação visual que levem o consumidor a engano". [não li o código do Conar] — [TNH1, 25/06/2025](https://www.tnh1.com.br/noticia/nid/imagens-de-refeicoes-feitas-com-ia-no-ifood-irritam-consumidores/)

**Referência estrangeira útil para traçar a linha (não vale no Brasil)**
- Califórnia, AB 723 (Código de Negócios e Profissões, Seção 10140.8), em vigor desde 01/01/2026 segundo a imprensa do setor: "'digitally altered image' means an image [...] that has been altered through the use of photo editing software or artificial intelligence to add, remove, or change elements in the image, including, but not limited to, fixtures, furniture, appliances, flooring, walls, paint color, hardscape, landscape, facade, floor plans, and elements outside of, or visible from, the property, including, but not limited to, streetlights, utility poles, views through windows, and neighboring properties." E não inclui imagem em que "only lighting, sharpening, white balance, color correction, angle, straightening, cropping, exposure, or other common photo editing adjustments are made that do not change the representation of the real property." [parcial; texto legal reproduzido por empresa de fotografia; o site oficial do legislativo devolveu 403] — [Open Homes, reprodução da Seção 10140.8](https://www.open-homes.com/blog/what-you-need-to-know-about-ab-723-digitally-altered-photo-disclosure/)
- A análise legislativa de uma versão anterior do projeto traz a mesma lista de exclusões ("lighting, sharpening, white balance, color correction, angle, straightening, cropping, exposure"). [parcial] — [Senado da Califórnia, Comissão Judiciária, análise do AB 723, versão de 02/07/2025, audiência de 15/07/2025](https://sjud.senate.ca.gov/media/1938)
- A lei exige divulgação da alteração e acesso à imagem original "via link, URL or QR code". [parcial] — [Inman, 23/01/2026](https://www.inman.com/2026/01/23/what-you-should-know-about-californias-new-listing-photo-law/)

### Inferences
- Enquadrar nas regras cada operação: corte, nivelamento, correção de verticais e de lente não escondem defeito nem acrescentam atributo, logo não tocam o texto da Airbnb; a lei californiana as cita pelo nome como ajuste comum ("angle, straightening, cropping"). Outpainting e novo ponto de vista gerado acrescentam ou mudam elementos e caem no lado da alteração.
- Corte também pode enganar por omissão (CDC, art. 37, § 1º e § 3º) se tirar do quadro um dado essencial de forma sistemática, por exemplo esconder sempre que o quarto não tem janela. É leitura minha, não achei caso julgado.
- Art. 36, parágrafo único, e art. 38 dão uma razão prática para guardar a foto original e o registro do que foi feito em cada imagem: é a prova de que a imagem corresponde ao real. O projeto já proíbe sobrescrever o original; vale juntar um registro das operações.
- Quem responde: o texto fala em "fornecedor" (arts. 30, 35) e em "quem as patrocina" (art. 38), ou seja, o anfitrião e o restaurante. O art. 67 alcança quem "fazer ou promover" a publicidade, o que em tese pode incluir quem produz a imagem. Interpretação jurídica: precisa de advogado para confirmar.
- No iFood há uma diferença de redação entre a nota de 2025 ("melhoradas ou geradas [...] somente se representarem de forma coerente") e o guia de 2026 (IA permitida "desde que marcadas como ilustrativas"). Para foto real apenas melhorada (luz, cor, corte), o guia trata como edição básica e não fala em aviso. Para foto com parte gerada, o caminho prudente é o aviso na descrição, que é texto da plataforma e não fere a regra do projeto de não pôr texto dentro da imagem.

### Gaps
- Não li os Termos e Condições do iFood para parceiros nem a "política de uso de imagens" citada na nota; ficam atrás de login no Portal do Parceiro. A regra exata sobre foto real melhorada por IA segue sem texto primário.
- A posição da 99Food ("não recomenda" IA) aparece só em trecho de busca do Tecnoblog; a página devolveu 403 e não foi lida.
- A Airbnb não publica data de revisão nas páginas; não sei quando a frase sobre IA entrou no artigo 2895.
- Não encontrei decisão judicial brasileira sobre foto de anúncio de hospedagem ou de cardápio alterada por IA. Não pesquisei jurisprudência de forma sistemática.
- O texto final do AB 723 não foi lido no site oficial; a redação citada vem de reprodução por terceiro e de análise de versão anterior.

---

## B1. Ângulos em foto de comida: de cima (90°), 45° e lateral; enquadramento, fundo, objetos de cena e formatos

### Takeaway
As plataformas e as fontes de ofício concordam: de cima para pratos planos e que valem pelo arranjo (pizza, bowl, açaí, travessa); 45° como ângulo versátil que imita quem está sentado à mesa; lateral para o que vale pela altura e pelas camadas (hambúrguer, sanduíche, bolo, bebida). O prato deve aparecer inteiro, centralizado, com fundo neutro e sem enfeite que confunda o que vem no pedido; o iFood orienta proporção 4:3.

### Cited Findings
**iFood (fonte primária)**
- "ângulo 45° — é o mais versátil e simula a visão de quem está sentado à mesa [...] Funciona bem para hambúrgueres, pratos executivos, saladas e porções com altura, porque mostra volume, camadas e textura ao mesmo tempo; ângulo 90° (vista de cima) — [...] valoriza a organização dos ingredientes. É ideal para pizzas, bowls, açaí e pratos em travessas [...]; ângulo lateral (0° ou 180°) — a câmera fica na altura do prato, sem inclinação, destacando a altura e as camadas. Funciona bem para hambúrgueres artesanais, sanduíches, crepes e pratos com molhos aparentes ou recheios bem definidos." [integral] — [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/)
- Critério de escolha: "priorize a foto que mostra o produto do jeito mais próximo de como ele chega ao cliente"; para hambúrguer, "Prefira uma foto real do lanche montado, já na embalagem ou no papel que você utiliza na entrega." [integral] — [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/)
- "Especificações técnicas oficiais do iFood [...] formato — JPG, JPEG ou PNG; resolução recomendada — 300 x 275 pixels; tamanho máximo do arquivo — até 10 MB; quantidade — 1 foto por produto." E: "configure o celular para fotografar em proporção 4:3 em alta qualidade e, na edição, redimensione para o formato final"; no corte, "enquadrar o prato no centro da composição, respeitando a proporção 4:3". [integral] — [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/)
- "Para aplicativos de delivery, o formato correto é o 4×3." [parcial] — [iFood, "15 dicas para tirar fotos de comida com o celular", 11/07/2025](https://blog-parceiros.ifood.com.br/foto-de-comida/)
- Fundo: "quanto mais neutro, melhor". Funcionam madeira, mármore ou pedra, toalha lisa (cinza, bege ou branca), cartolina neutra. Prejudicam: estampas, superfícies sujas ou riscadas, "Fundos com outros pratos ou objetos em evidência". [integral] — [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/)
- Zoom digital: "Esse recurso faz com que a imagem perca definição [...] O ideal é levar a câmera mais perto do objeto". [parcial] — [iFood, "15 dicas", 11/07/2025](https://blog-parceiros.ifood.com.br/foto-de-comida/)
- Hambúrguer visto de cima: "Quando você faz isso apenas com o hambúrguer, será difícil ver além do pão"; a vista de cima serve ao combo com fritas e bebida. Melhor ângulo: "um pouco abaixo ou acima do nível dos olhos". [parcial] — [iFood, "Fotos de hambúrguer: veja como tirar as melhores", 14/05/2024, atualizado em 01/08/2025](https://blog-parceiros.ifood.com.br/fotos-hamburguer/)

**Outras plataformas**
- Uber Eats: "It's up to you if you'd like to shoot your dishes top-down or at a 45-degree angle"; de cima para pratos e bowls, 45° para hambúrgueres, sanduíches e itens altos; "Don't get too close where it's impossible to tell what the ingredients and portion size are." [parcial, via resumo automático; sem data] — [Uber Eats for Merchants, "Restaurant menu photography guidelines"](https://merchants.ubereats.com/nl/en/restaurant-submitted-photos)
- Uber Eats, foto do item: centralizada ("os itens não devem aparecer nos cantos nem fora de enquadramento"), "proporção entre 5:4 e 6:4 (recomendado)", um item só por foto, sem pessoas "(exceto mãos)", sem texto; arquivo jpg, png ou gif, até 10 MB, largura de 550 a 10.000 px e altura de 440 a 10.000 px. [integral; sem data] — [Uber, diretrizes de fotos](https://help.uber.com/pt-BR/merchants-and-restaurants/article/diretrizes-sobre-fotografias?nodeId=6985355b-0426-4523-94f2-89bb9b0566e9)
- DoorDash: "An overhead shot for flat dishes like pizza, salads, and bowls. A 45-degree angle for plated entrées. Eye level for tall items like burgers, layered desserts, and drinks". [parcial; 21/12/2026] — [DoorDash, blog para comerciantes](https://merchants.doordash.com/en-us/blog/restaurant-menu-photography)
- DoorDash, requisitos: mínimo 1400 × 800 px, até 2 MB; "Landscape 16:9 aspect ratio only"; "At least 80% of the item must be visible in the frame"; "Make sure the item fills 50–70% of the frame"; "Don't crop vertical photos to fit 16:9 (this often cuts off the item)"; fundo simples, "Avoid flashy, cluttered, or photoshopped backgrounds"; ingredientes soltos só "as accents" e "only for scale, not decoration or confusion"; sem "hero shots" com vários itens vendidos em separado. [integral; sem data] — [DoorDash, "Why Your DoorDash Menu Photos Were Rejected"](https://help.doordash.com/en-us/merchants/article/common-photo-issues-explained)
- Deliveroo: "All menu item images should have one dish in the centre of the photo that clearly shows the ingredients"; mínimo 1200 × 675 px, paisagem, JPEG até 8 MB; "always make sure that the entire dish is in shot with sufficient space, as the platform will crop the images to a 1:1 ratio"; "For stackable items such as burgers, sandwiches, cakes and drinks, a side-on (45 degree) angle looks the best"; não aceita mãos, rostos, texto, marca-d'água nem "raw ingredients placed around the dishes" em destaque. [integral; 02/09/2026] — [Deliveroo, "How to upload your own photos in Menu Manager"](https://help.deliveroo.com/en/articles/3295699-sending-in-your-own-images-as-a-restaurant)
- 99Food sugere fotografar de cima (plano zenital) ou levemente inclinado e manter fundos limpos e parecidos entre as fotos. [trecho de busca; a página devolveu 429] — [99Food, guia "O que é uma boa foto de prato"](https://99app.com/99food/restaurantes/guias/o-que-e-uma-boa-foto-de-prato/)

**Fonte de ofício**
- Instituto de Educação Culinária (ICE), citando o fotógrafo "Leo": "Almost any dish will look good from an overhead angle"; a vista de cima "works well for flat foods like pizza, soup or pie"; "A burger photographed from above won't show nearly as much detail as a shot from the side"; lateral para "sandwiches, cakes and lasagna"; 45° "mimics how diners view food on the table" e "works for a wide variety of foods". [parcial; data não capturada] — [ICE, "Food Photography 102: Use These Angles to Level Up Your Images"](https://www.ice.edu/blog/food-photography-angles-and-composition)

### Inferences
- Tabela de trabalho (convenção, consolidada das fontes acima):

| Ângulo | Serve para | Evitar em |
|---|---|---|
| 90°, de cima (overhead, flat lay) | pizza, bowl, açaí, salada, travessa, sopa, combo arrumado | hambúrguer, sanduíche, bolo em fatia, bebida: some a altura |
| 45° (three-quarter) | prato executivo, porção com volume, sobremesa, hambúrguer; padrão quando há dúvida | pratos muito planos perdem o desenho do arranjo |
| Lateral, 0° (straight-on, eye level) | hambúrguer artesanal, sanduíche, crepe, bolo em camadas, bebida | pratos planos: vira uma linha |

- Reenquadrar comida a partir de uma só foto segue o mesmo limite da parte A: de uma foto a 45° sai um corte mais fechado ou outro formato, mas não a vista de cima; de uma foto de cima não sai a lateral do hambúrguer, porque as camadas não foram fotografadas. Gerar esse lado é inventar altura, recheio e porção, exatamente o que DoorDash ("portion size must be clear and realistic") e iFood ("coerente [com] o produto que será entregue") vedam.
- Formato: fotografar e entregar em 4:3 com o prato no centro e folga nas bordas atende o iFood e sobrevive a recortes quadrados ou 16:9 de outras vitrines. Esticar para caber no formato é rejeitado; corta-se.
- A regra do projeto de não pôr texto na imagem coincide com Uber Eats, DoorDash e Deliveroo.

### Gaps
- A "resolução recomendada — 300 x 275 pixels" do guia do iFood não é 4:3 (300/275 ≈ 1,09) e é baixa para tela atual. Pode ser o tamanho de exibição da miniatura. Sem acesso ao Portal do Parceiro não consegui conferir a especificação na origem; tratar como dado a verificar antes de fixar tamanho de entrega.
- Não achei, em fonte do iFood, quanto do quadro o prato deve ocupar; os números (50–70% do quadro, 80% do item visível) são da DoorDash.
- DoorDash diverge consigo mesma sobre a miniatura: a central de ajuda fala em 16:9, o blog em "centered square".
- Formato da foto de capa do iFood: só trecho de busca do Olhar Digital (horizontal, a partir de 1200 px), não lido.
- Sebrae: o e-book do setor alimentício e o artigo sobre fotos não abriram (página dependente de script); ficou só o trecho de busca "ser realista no tamanho das porções". Sem citação utilizável.
- Uber Eats não é referência operacional no Brasil; usei só como comparação. Não verifiquei a situação atual do serviço no país.

---

## B2. Como o ângulo conversa com a direção da luz (textura e brilho) e a ligação com a parte A

### Takeaway
Luz lateral dá textura e volume; contraluz, ou contraluz lateral, dá brilho a líquidos, caldas e superfícies úmidas; luz frontal e flash achatam. O brilho especular depende da posição da câmera em relação à luz, então ângulo e luz são escolhidos juntos na captura, e é por isso que um ponto de vista gerado depois não tem de onde tirar os brilhos e reflexos corretos.

### Cited Findings
- iFood: luz natural de janela "entrando pela lateral do enquadramento, em um ângulo de aproximadamente 90 graus. A luz frontal tende a deixar a imagem sem profundidade, enquanto a luz traseira pode criar silhuetas. Já a iluminação lateral ajuda a destacar texturas e dar mais volume ao prato." Sem luz natural: LED lateral "a cerca de 50 cm" e rebatedor de cartolina branca do lado oposto. [integral] — [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/)
- iFood, sobre brilho: "Os alimentos parecem mais apetitosos quando trazem certo nível de brilho. [...] O brilho deve estar limitado aos componentes da refeição", sem cintilar em pratos e utensílios; flash "gera uma luz intensa que ofusca os relevos dos alimentos". [parcial] — [iFood, "15 dicas", 11/07/2025](https://blog-parceiros.ifood.com.br/foto-de-comida/)
- Canon: "The key to emphasising the textures in this shot is dimensionality, which can be created by using the shadows cast by side light or semi-backlight." E: "The dimensionality can change depending on your camera angle, so move around and see what works best for you." [parcial; data não capturada com segurança] — [Canon Snapshot, "What's a Simple Way to Capture the Texture of Food?"](https://snapshot.asia.canon/en/article/whats-a-simple-way-to-capture-the-texture-of-food)
- Contraluz (backlighting): "an ideal position for beverages or soups. It adds sheen and highlights the liquid properties of food. [...] It makes it gleam and brings out its texture. But it can be tricky to work with", porque o fundo estoura e a frente escurece. [parcial; publicado em 25/04/2020, atualizado em 18/10/2024] — [ExpertPhotography, "Food Photography Lighting (One Light Set Ups You Should Try)"](https://expertphotography.com/food-photography-lighting/)
- Interação direta entre ângulo e luz: "Don't shoot at a low angle when using backlighting. You end up capturing the light source in the photo. And this causes the back highlights of your photo to be very blown out." No exemplo de contraluz o autor usou a câmera "at around 75 degrees relative to my set". [parcial] — [ExpertPhotography, mesma página](https://expertphotography.com/food-photography-lighting/)
- Contraluz lateral (luz entre 10 e 11 horas no mostrador): "you get backlight surface shine without the risk of overexposure". Luz frontal e luz de cima: "Your images will look flat and lack dimension." [parcial] — [ExpertPhotography, mesma página](https://expertphotography.com/food-photography-lighting/)
- DoorDash: "Bright, even lighting. No harsh shadows [...] or blown-out highlights"; "Make sure details are visible in both highlights and shadows". [integral] — [DoorDash, central de ajuda](https://help.doordash.com/en-us/merchants/article/common-photo-issues-explained)
- Deliveroo: "Use natural light: Try to avoid reflections and dark shadows". [integral] — [Deliveroo, Menu Manager](https://help.deliveroo.com/en/articles/3295699-sending-in-your-own-images-as-a-restaurant)
- Dependência do ponto de vista, do lado da edição por IA: "Mirror images must preserve pose and depth; highlight positions should vary with surface curvature and viewpoint. Failures include 'floating' reflections or highlights that remain fixed despite evident shape or view changes." E, em edição em geral: "removing an object should also remove its shadow, reflections, and interactions with nearby objects." [parcial] — [Pu et al., PICABench, arXiv:2510.17681v2, resumo e apêndice A.1.1](https://arxiv.org/html/2510.17681v2)

### Inferences
- Pares que funcionam, pela convenção das fontes: de cima com luz lateral rasante (a textura aparece pela sombra curta de cada relevo); 45° com luz lateral ou contraluz lateral (volume e um pouco de brilho); lateral com luz de lado e rebatedor na frente (camadas legíveis). Contraluz puro pede câmera alta; em ângulo baixo a fonte entra no quadro e estoura.
- Ligação com a parte A, com a ressalva correta de física: a sombra projetada sobre superfície fosca pertence à cena e não muda quando a câmera se move; o que muda é quanto dela fica visível, e a parte encoberta nunca foi registrada. Já o brilho especular (o reflexo da luz em molho, calda, vidro, piso polido, bancada de pedra) e os reflexos em espelho e janela mudam de lugar com a câmera. Um novo ponto de vista precisa, portanto, de reflexos e brilhos que a foto original não contém e de trechos de sombra que estavam escondidos. O modelo os inventa, e o PICABench mostra que esse é justamente um ponto fraco atual.
- Consequência prática: reenquadramento por pixels mantém luz, sombra e brilho coerentes sem esforço, porque são os da captura. Qualquer mudança gerada de ponto de vista em cena com superfície brilhante (cozinha, banheiro, piso laminado, prato com molho) é onde o erro tende a aparecer primeiro. Vale conferir janelas, espelhos e brilhos antes de aceitar a imagem.

### Gaps
- As fontes de luz são guias de ofício e de fabricante; nenhuma mede o efeito. Não encontrei estudo que quantifique preferência por direção de luz em foto de comida.
- A afirmação de que a sombra em superfície fosca independe do ponto de vista é óptica básica e está aqui sem fonte aberta nesta pesquisa.
- A página do Photofocus sobre direção de luz devolveu 404; a da B&H, 403. Não lidas.

---

## B3. Evidência medida versus convenção de ofício

### Takeaway
Quase tudo sobre ângulo em foto de comida é convenção profissional repetida por plataformas. A única comparação experimental direta que localizei é uma monografia de graduação de 2017, lida só no resumo: o ângulo de três quartos teve melhor avaliação de sabor, atratividade e vontade de comer, e a vista de cima associou a marca a modernidade. Os números de venda divulgados por plataformas são autodeclarados e sem método público.

### Cited Findings
- "Through a series of four experiments we show that photos of food taken from a three-quarter downward looking angle are evaluated more favorably in terms of perceived taste, attractiveness, and desire to eat the food, while photos of food taken from an overhead angle create brand perceptions associated with progressiveness and trendiness." [resumo; trabalho de conclusão de graduação, sem revisão por pares; amostra não informada no resumo] — [Jacobs, A. B., "Impact of Photo Angle on Food Perceptions and Evaluation", Universidade de San Diego, 2017](https://digital.sandiego.edu/honors_theses/42)
- "87% of consumers have chosen what to eat on a delivery app because of an appealing photo or video of the item, including 95% of Millennials (*based on DoorDash 2026 Restaurant Industry Trends Report)." [parcial; pesquisa da própria empresa, método não lido] — [DoorDash, blog para comerciantes, 21/12/2026](https://merchants.doordash.com/en-us/blog/restaurant-menu-photography)
- "a alta nas vendas do delivery é de, no mínimo, 15%, caso as fotos sejam realmente boas. Por sua vez, colocar apenas algumas imagens no cardápio leva ao aumento de 10%." O texto não indica fonte nem método. [parcial] — [iFood, "15 dicas", 11/07/2025](https://blog-parceiros.ifood.com.br/foto-de-comida/)
- "A conversão de vendas no aplicativo é superior com fotos verdadeiras." Afirmação da plataforma, sem número nem método. [integral] — [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/)
- Sobre as próprias regras de ângulo, as plataformas as apresentam como ponto de partida, não como resultado de teste: "Each type of dish has a good starting angle". — [DoorDash, blog para comerciantes](https://merchants.doordash.com/en-us/blog/restaurant-menu-photography)

### Inferences
- A regra "45° por padrão" tem um apoio experimental fraco (um trabalho de graduação) e muito apoio de convenção. A regra "de cima para prato plano, lateral para prato alto" é só convenção, mas decorre de geometria simples: mostra-se a face que contém a informação do prato.
- Os percentuais de venda não devem ser usados como promessa a cliente. O que se pode dizer com segurança é que as plataformas afirmam que foto real e fiel converte mais, sem publicar os dados.
- O melhor dado para a empresa seria próprio: mesma loja, mesmo prato, duas fotos, comparar pedidos por período. Não há substituto publicado.

### Gaps
- O artigo de conferência "The Effect of Camera Viewing Angle on Product Digital Presentation Perception" (HCII 2022, DOI 10.1007/978-3-031-05897-4_18) apareceu em lista de referências; a página da editora devolveu 503. Não li, não sei o que encontrou nem se trata de comida.
- Não li o texto completo da monografia de 2017: tamanho de amostra, estímulos e tamanho de efeito desconhecidos.
- Não encontrei estudo revisado por pares que compare ângulos de foto de comida em intenção de compra, nem estudo algum em aplicativo de delivery brasileiro.
- Estudos sobre empratamento (empilhado ou espalhado) e percepção de porção apareceram na busca, mas manipulam o prato, não a câmera; não foram lidos.

---

## Rastreabilidade: tabela de evidências, consultas feitas e material inacessível

### Takeaway
Cada afirmação decisiva está ligada a uma fonte aberta nesta pesquisa; onde só houve trecho de busca ou resumo, isso está dito na linha. As lacunas mais sérias são os termos do iFood atrás de login, a documentação da Adobe e da DxO (bloqueadas) e a falta de avaliação publicada do gerador em uso.

### Cited Findings

**Tabela de evidências**

| Código | Afirmação | Fonte e local exato | O que a evidência mostra | Limite ou contraponto | Confiança e motivo |
|---|---|---|---|---|---|
| E01 | Perspectiva depende só da posição da câmera; corte equivale a lente mais longa | [Wikipedia, "Perspective distortion (photography)"](https://en.wikipedia.org/wiki/Perspective_distortion), introdução e exemplo 28/50/70 mm; lida em 25/12/2026 | Mesma distância dá mesma geometria; cortes com a mesma cobertura são idênticos | Enciclopédia aberta; fato de óptica geométrica aceito | Alta: princípio físico, coerente com E02 |
| E02 | Homografia cobre plano e câmera que só gira; com translação depende do plano | [OpenCV 4.x, tutorial de homografia](https://docs.opencv.org/4.x/d9/dab/tutorial_homography.html), "What is the homography matrix?"; [Wikipedia, "Homography (computer vision)"](https://en.wikipedia.org/wiki/Homography_(computer_vision)), "3D plane to plane equation" | Lista dos três casos; fórmula H = R − t·nᵀ/d | Não abri Hartley e Zisserman | Alta: documentação técnica e matemática padrão |
| E03 | Correção de verticais deforma a imagem existente e tem custo de borda e proporção | [darktable, "rotate and perspective"](https://docs.darktable.org/usermanual/development/en/module-reference/processing-modules/rotate-perspective/); [Wikipedia, "Perspective control"](https://en.wikipedia.org/wiki/Perspective_control), "During digital post-processing"; [DxO, guia](https://userguides.dxo.com/viewpoint/en/volume-deformation-correction/) | "warping the image"; objetos "squat"; "significant cropping" | Trecho da Wikipedia com "[citation needed]"; Adobe não lida | Média-alta: três fontes concordam, uma delas frágil |
| E04 | Nova vista exige preencher regiões encobertas | [arXiv:2511.12675](https://arxiv.org/html/2511.12675), introdução, 16/11/2025 | Amostra correta = visível preservado + encoberto "plausibly inpainted" | Fala de avaliação, não de imóveis | Alta: é definição do problema |
| E05 | Editores gerais erram a pose de câmera pedida | [arXiv:2604.04911v2](https://arxiv.org/html/2604.04911), seção 1 e Tabela 2, 08/04/2026 | Erro de vista 0,80 a 0,92 em Nano-Banana, Seedream4, QwenImageEdit, LongCat; 0,243 no modelo dos autores | Autores vendem o próprio modelo; sem replicação; GPT Image fora da tabela | Média: medição geométrica séria, uma só fonte |
| E06 | Edição por IA ainda falha em sombra, reflexo e brilho | [arXiv:2510.17681v2](https://arxiv.org/html/2510.17681v2), seção 4.2, 21/10/2025 | Modelos abertos abaixo de 60; GPT-Image-1 e Seedream 4.0 pouco acima | Avalia edições gerais, não mudança de câmera; modelos de 2025 | Média: aplicação ao nosso caso é por analogia |
| E07 | Síntese de vista degrada com entrada única em cena de imóvel e com vista distante da original | [arXiv:2503.14489v2](https://arxiv.org/html/2503.14489v2), seção 4 e apêndice A, 01/04/2025 | Limitações escritas pelos autores | Um modelo específico | Alta para o modelo; média como regra geral |
| E08 | LoRA de múltiplos ângulos não traz limitações nem teste independente | [Hugging Face, fal](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA), ficha inteira, sem data | 96 poses; treino em renders sintéticos | Lida via resumo automático | Média |
| E09 | Fabricante do gerador admite falha de consistência e de composição | [OpenAI, "Image generation"](https://platform.openai.com/docs/guides/image-generation), seção "Limitations", lida em 26/12/2026 | Texto das limitações | Não fala de câmera; página cita versões 2.5 e 2.6 | Alta para o que diz; não mede nada |
| E10 | Airbnb remove conteúdo em que IA esconde defeito ou acrescenta atributo | [Airbnb, artigo 2895](https://www.airbnb.com/help/article/2895), "Listing accuracy", sem data, lida em 25/12/2026 | Citação literal | Sem data de vigência; não cita corte, perspectiva nem outpainting | Alta |
| E11 | Política de conteúdo da Airbnb inclui conteúdo gerado ou editado por IA | [Airbnb, artigo 546](https://www.airbnb.com/help/article/546), parágrafo inicial | Citação literal | Não define o que é enganoso | Alta |
| E12 | iFood: IA permitida, com aviso de imagem ilustrativa na descrição; foto real recomendada | [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/), seção "Foto real vs foto gerada por IA" e FAQ | Citação literal | É blog, não os Termos; termos não lidos | Média-alta |
| E13 | iFood: imagem melhorada ou gerada só se coerente com o produto entregue; sanções de advertência a exclusão | [TNH1, 25/06/2025](https://www.tnh1.com.br/noticia/nid/imagens-de-refeicoes-feitas-com-ia-no-ifood-irritam-consumidores/) | Nota da empresa reproduzida | Fonte secundária; autoria "Redação" | Média |
| E14 | CDC: publicidade enganosa, ônus da prova, oferta vincula, crimes | [Lei 8.078/1990, compilada](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm), arts. 30, 35, 36, 37, 38, 66 a 69 | Texto legal literal | Aplicação a foto editada é interpretação; sem jurisprudência | Alta para o texto; média para a aplicação |
| E15 | Lei da Califórnia trata ângulo, endireitar e cortar como ajuste comum, e acrescentar ou mudar elementos como alteração | [Open Homes](https://www.open-homes.com/blog/what-you-need-to-know-about-ab-723-digitally-altered-photo-disclosure/), reprodução de 10140.8(b); [Senado da Califórnia](https://sjud.senate.ca.gov/media/1938), 15/07/2025; [Inman, 23/01/2026](https://www.inman.com/2026/01/23/what-you-should-know-about-californias-new-listing-photo-law/) | Definição e exclusões | Lei estrangeira, de venda de imóveis; texto oficial não lido | Média |
| E16 | Deliveroo proíbe imagem gerada por IA e rejeita sinais óbvios de edição | [Deliveroo, Menu Manager](https://help.deliveroo.com/en/articles/3295699-sending-in-your-own-images-as-a-restaurant), 02/09/2026 | Citação literal | Não opera no Brasil | Alta |
| E17 | Ângulos por tipo de prato segundo o iFood | [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/), "Os 3 ângulos" | Citação literal | Convenção, sem dado | Alta para a orientação |
| E18 | Mesma divisão de ângulos em DoorDash, Uber Eats, Deliveroo e ICE | [DoorDash](https://merchants.doordash.com/en-us/blog/restaurant-menu-photography); [Uber Eats](https://merchants.ubereats.com/nl/en/restaurant-submitted-photos); [Deliveroo](https://help.deliveroo.com/en/articles/3295699-sending-in-your-own-images-as-a-restaurant); [ICE](https://www.ice.edu/blog/food-photography-angles-and-composition) | Quatro fontes independentes concordam | Uber lida via resumo automático | Alta como convenção |
| E19 | Formato e especificação do iFood: 4:3, JPG/JPEG/PNG, até 10 MB, 1 foto por produto, 300 × 275 px recomendados | [iFood, guia de 20/05/2026](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/), "Especificações técnicas oficiais" | Citação literal | 300 × 275 não é 4:3; não conferido no Portal | Média |
| E20 | Enquadramento: item inteiro, centralizado, 50–70% do quadro, fundo simples, sem esticar | [DoorDash, central de ajuda](https://help.doordash.com/en-us/merchants/article/common-photo-issues-explained) | Requisitos literais | Regra da DoorDash, não do iFood | Alta para a fonte; média como padrão geral |
| E21 | Luz lateral para textura; contraluz para brilho; ângulo baixo com contraluz estoura | [iFood, guia](https://blog-parceiros.ifood.com.br/como-tirar-foto-de-comida-para-delivery/); [Canon](https://snapshot.asia.canon/en/article/whats-a-simple-way-to-capture-the-texture-of-food); [ExpertPhotography](https://expertphotography.com/food-photography-lighting/) | Três guias concordam | Ofício, sem medição | Média-alta como convenção |
| E22 | Três quartos avaliado melhor que vista de cima em sabor e vontade de comer | [Jacobs, 2017](https://digital.sandiego.edu/honors_theses/42), resumo | Quatro experimentos, resultado declarado | Graduação, sem revisão por pares, só resumo lido | Baixa |
| E23 | Grande-angular estica objetos na borda; correção troca um defeito por outro | [Wikipedia, "Rectilinear lens"](https://en.wikipedia.org/wiki/Rectilinear_lens); [Shih et al., SIGGRAPH 2019](https://people.csail.mit.edu/yichangshih/wide_angle_portrait/) | Descrição do efeito; correção local por projeção estereográfica | Artigo trata de rostos; só resumo lido | Média |

**Consultas feitas (buscador, 25–26/12/2026)**
1. Airbnb listing photos policy digitally altered AI-generated images misleading
2. iFood parceiros fotos cardápio inteligência artificial regras imagens geradas por IA
3. single image novel view synthesis hallucination occluded regions evaluation benchmark 2025 camera control image editing
4. Qwen-Image-Edit multiple angles LoRA camera angle limitations consistency
5. Airbnb help "listing" photos must accurately represent "digitally" altered host ground rules listing accuracy
6. iFood parceiros como tirar fotos do cardápio tamanho da imagem formato ângulo dicas
7. Uber Eats merchant photo guidelines menu item photos angle 45 degrees overhead requirements
8. DoorDash merchant photo guidelines menu photos rejected requirements angle background
9. Deliveroo restaurant menu photo guidelines requirements dish centred overhead
10. Adobe Lightroom Classic Upright Transform guided vertical "Constrain Crop" perspective correction help
11. DxO ViewPoint volume deformation correction wide-angle stretched faces edges documentation
12. site:blog-parceiros.ifood.com.br fotos cardápio dicas foto do prato
13. study camera angle food photograph overhead vs 45 degree purchase intention appetizing experiment
14. California AB 723 digitally altered images real estate listing disclosure text "digitally altered image" definition
15. FLUX Kontext OR "Nano Banana" OR "GPT Image" change camera angle of photo benchmark viewpoint editing consistency failure evaluation arXiv 2025
16. iFood portal do parceiro foto do item requisitos resolução proporção "foto" cardápio regras imagem reprovada
17. food photography backlight side light texture shine "specular" highlights angle of camera professional guide
18. "camera angle" food image experiment "diagonal" OR "overhead" OR "top view" perceived tastiness portion size study journal
19. Adobe Photoshop Generative Expand help "generates" content beyond canvas outpainting what it creates documentation
Além disso: busca interna no Blog iFood para Parceiros por "foto", de onde saíram os três artigos do iFood.

**Material inacessível ou não lido**
- Tecnoblog, "iFood até libera IA em fotos de cardápios, mas recomenda cautela" (403, matéria e fórum).
- Tecmundo, matéria sobre IA em fotos de delivery e propaganda enganosa (falha de conexão).
- Adobe: Upright no Lightroom Classic e no Camera Raw; Generative Expand (403).
- DxO ViewPoint: capítulo de deformação de volume (só a página inicial abriu); manual em PDF na B&H (403).
- Assembleia da Califórnia (leginfo), LegiScan e CalMatters para o texto do AB 723 (403).
- Hugging Face, ficha do Stable Virtual Camera (401).
- Springer, capítulo HCII 2022 sobre ângulo de câmera (503).
- ACM, Carroll et al. 2009 (403).
- 99Food, guias de foto (429).
- Sebrae, e-book do setor alimentício e artigo sobre fotos de comida (página sem conteúdo sem script).
- Photofocus (404) e B&H Explora (403) sobre luz em foto de comida.
- Termos e Condições e política de imagens do iFood para parceiros (exigem login; não tentei).
- Uber Eats, página holandesa de comerciantes: bloqueada ao acesso direto (406); lida só pelo resumo automático da ferramenta de busca.

### Inferences
- As conclusões de geometria (A1, A4) apoiam-se em princípio físico e matemático e não dependem de modelo ou data; as de IA (A2) envelhecem rápido e valem para os modelos testados em 2025 e início de 2026.
- As regras de plataforma têm data de leitura, não de vigência: Airbnb e Uber não datam as páginas.

### Gaps
- Faltou confirmação independente para E05 (um só benchmark) e para E12/E13 (falta o texto dos Termos do iFood).
- Nenhum teste próprio foi feito nesta pesquisa: não medi perda de nitidez em correção de verticais nem fidelidade de saída de gerador algum.
