# Artigos do blog da FORSTER (desde 05/10/2026). O gen_site.py monta uma pagina por artigo em
# public/blog/<slug>.html e a lista em public/blog/index.html. Artigo novo entra no TOPO da lista.
# Texto segue o Manual de Escrita (_Interno/Processos/Padrao_Escrita_Forster.md): a FORSTER fala
# "voce", sem travessao, sem "estrategia". Fato so do que o site ja diz ou do que a gente viveu.

ARTIGOS = [
    {
        "slug": "dominio-com-br-onde-registrar-e-em-nome-de-quem",
        "data": "2026-12-15",
        "titulo": "Domínio .com.br: onde registrar e em nome de quem deixar",
        "desc": "O domínio é o endereço do site da empresa. Veja onde registrar um .com.br, como escolher o nome e por que ele deve ficar no CPF ou CNPJ do dono.",
        "servico": ("Criação de sites", "/sites"),
        "corpo": """
<p>Antes de o site ir para o ar, a empresa precisa de um endereço na internet. Esse endereço é o domínio, a parte que a pessoa digita no navegador, como o nome da sua empresa seguido de .com.br.</p>
<h2>O que é o domínio</h2>
<p>O domínio é o nome do seu site na internet. Quando alguém digita esse nome, o navegador encontra o site e mostra a página.</p>
<p>O mesmo domínio também pode ser usado no e-mail da empresa, como contato seguido do nome do seu site. Assim, o cliente vê o mesmo nome no cartão, no site e na mensagem que recebe de você.</p>
<h2>Onde se registra um .com.br</h2>
<p>Os domínios que terminam em .br, como o .com.br, são registrados no Registro.br, o serviço oficial dos domínios .br. O registro pode ser feito por uma pessoa, com CPF, ou por uma empresa, com CNPJ, desde que estejam estabelecidas no Brasil.</p>
<p>O registro é pago por ano. Para manter o endereço, é preciso manter esse pagamento em dia.</p>
<p>No site do Registro.br, você pesquisa se o nome que você quer está livre. Se a resposta for que o domínio está disponível para registro, ele pode ser registrado. Se já existir um domínio igual ou equivalente no nome de outro titular, o registro não é permitido.</p>
<h2>Como escolher o nome</h2>
<p>O nome do domínio costuma ser o nome da empresa, do jeito que os clientes já falam. Na hora de escolher, vale pensar em algumas perguntas:</p>
<ul>
<li>Uma pessoa consegue escrever o endereço depois de ouvir você falar o nome em voz alta?</li>
<li>O nome é curto o bastante para caber num cartão e numa fachada?</li>
<li>O nome combina com o perfil da empresa no Instagram e com a ficha da empresa no Google?</li>
</ul>
<p>Quando o nome da empresa já está registrado por outra pessoa, dá para procurar uma variação, como o nome da empresa junto com a cidade.</p>
<h2>O domínio precisa ficar no seu nome</h2>
<p>A pessoa ou a empresa que aparece como titular é a responsável pelo domínio. No Registro.br, o titular é o CPF ou o CNPJ informado no registro, e só quem administra esse CPF ou CNPJ no Registro.br pode registrar novos domínios e alterar os dados de contato.</p>
<p>Por isso, o domínio da empresa deve ficar no CNPJ da empresa ou no CPF de quem é dono dela. Assim, o endereço continua com você mesmo se trocar de fornecedor do site, desde que a conta do Registro.br também seja sua.</p>
<p>No trabalho da FORSTER, o site é publicado no seu endereço, e o domínio fica no seu nome. Se você ainda não tem um domínio, a gente ajuda a registrar.</p>
<h2>Se a empresa já tem um domínio</h2>
<p>É comum o domínio ter sido registrado há anos por outra pessoa, como um funcionário que já saiu ou quem fez o primeiro site. Antes de começar um site novo, vale descobrir três coisas:</p>
<ul>
<li>Em qual CPF ou CNPJ o domínio está registrado.</li>
<li>Quem tem acesso à conta do Registro.br em que ele foi registrado.</li>
<li>Até quando o registro está pago.</li>
</ul>
<p>Com essas respostas em mãos, a gente vê se o site novo pode ser publicado no endereço que os seus clientes já conhecem.</p>
<h2>O endereço é o começo do site</h2>
<p>O domínio é o primeiro passo, e o site é o que a pessoa encontra quando digita esse endereço. A gente escreve o texto a partir da conversa com você, desenha cada página e publica o site no seu domínio, com a estrutura que o Google precisa para entender quem você é, o que faz e onde atende.</p>
<p>Se você tem uma empresa em Igrejinha ou no Vale do Paranhana e quer colocar o site no ar no seu endereço, conte para a gente quais serviços a empresa oferece e se ela já tem um domínio. A partir daí, a gente explica os próximos passos.</p>
""",
        "faq": [
            ("Onde registro um domínio .com.br?",
             "No Registro.br, o órgão responsável pelos domínios que terminam em .br. O registro pode ser feito com CPF ou com CNPJ de quem está estabelecido no Brasil."),
            ("Em nome de quem o domínio deve ficar?",
             "No CNPJ da empresa ou no CPF de quem é dono dela. Assim, o endereço continua com você mesmo se trocar de fornecedor do site, desde que a conta do Registro.br também seja sua."),
            ("A FORSTER me ajuda a registrar o domínio?",
             "Ajuda. O registro é feito no seu CPF ou CNPJ, e o domínio fica no seu nome. O site é publicado no seu endereço."),
        ],
    },
    {
        "slug": "quanto-tempo-leva-para-colocar-um-site-no-ar",
        "data": "2026-12-01",
        "titulo": "Quanto tempo leva para colocar um site no ar e o que mais pesa no prazo",
        "desc": "O prazo de um site depende do tamanho dele e do material que já existe. Veja as etapas, o que mais pesa e o que você pode fazer para ajudar.",
        "servico": ("Criação de sites", "/sites"),
        "corpo": """
<p>Quem decide fazer o site da empresa quer saber logo quando ele fica pronto. O prazo depende de duas coisas: o tamanho do site e o quanto já existe de material. Por isso, a gente combina o prazo na primeira conversa, depois de entender o que o site precisa apresentar.</p>
<h2>As três etapas de um site</h2>
<p>O trabalho começa por conhecer a empresa. A gente conversa e levanta a sua história, os seus serviços e o que os seus clientes precisam encontrar no site.</p>
<p>Depois, a gente escreve e desenha. O texto vem primeiro e o desenho vem junto, porque cada página é feita sob medida para o que ela precisa dizer.</p>
<p>A última etapa é publicar. O site vai para o ar no seu endereço depois de a gente conferir a velocidade, a leitura no celular e o que o Google precisa para entender a página.</p>
<h2>O texto é o que mais pesa no prazo</h2>
<p>Você não precisa chegar com o texto pronto. Ele nasce da conversa: você conta a sua história e explica os seus serviços, e a gente escreve. Antes de publicar, você revisa tudo.</p>
<p>Essa é a parte que mais pesa no prazo, porque é no texto que o site ganha a sua cara. Cada serviço é explicado do jeito que você explica para um cliente, e isso pede conversa, escrita e revisão.</p>
<p>A sua revisão também conta no prazo. Você revisa o trabalho por link, lê e aponta o que quer mudar. Quando você lê o texto sem demora, a etapa seguinte também começa sem demora.</p>
<h2>O tamanho do site e o material que já existe</h2>
<p>Um site com poucas páginas tem menos texto para escrever e para revisar. Um site com mais páginas leva mais tempo, porque cada página passa pelas mesmas etapas: conversa, texto, desenho e revisão.</p>
<p>Logotipo, fotos da empresa e da equipe, lista de serviços, telefone e horário de atendimento costumam ser o material de um site. Quando tudo isso já está reunido, o trabalho começa mais adiantado.</p>
<p>O tamanho e o material mudam de uma empresa para outra. Por isso, o prazo é combinado caso a caso, na conversa inicial.</p>
<h2>O endereço do site</h2>
<p>O domínio é o endereço que a pessoa digita para chegar ao site, como o nome da sua empresa seguido de .com.br. O site é publicado no seu endereço, e o domínio fica no seu nome. Se você ainda não tem um, a gente ajuda a registrar.</p>
<p>Se a empresa já tem um domínio, vale saber quem tem o acesso à conta em que ele foi registrado. Procurar esse acesso antes ajuda o site pronto a não ficar esperando o endereço.</p>
<h2>O que você pode fazer para ajudar</h2>
<ul>
<li>Reúna o logotipo, as fotos e a lista de serviços antes da primeira conversa.</li>
<li>Escolha uma pessoa da empresa para responder às dúvidas e aprovar o texto.</li>
<li>Leia o texto assim que o link chegar e mande os ajustes logo.</li>
<li>Confira quem tem o acesso ao domínio da empresa, se ele já existe.</li>
</ul>
<h2>Depois que o site está no ar</h2>
<p>Publicar o site e aparecer no Google são dois momentos diferentes. O site sai com a estrutura que o Google precisa para entender quem você é, o que faz e onde atende. Depois disso, o Google ainda precisa ler e guardar cada página, e isso pode levar de alguns dias a algumas semanas, sem prazo fixo.</p>
<p>Se você tem uma empresa em Igrejinha ou no Vale do Paranhana e quer saber quanto tempo o seu site levaria, conte para a gente quais serviços a empresa oferece e o que o site precisa apresentar. A conversa pode ser por chamada de vídeo, e é nela que a gente combina o prazo.</p>
""",
        "faq": [
            ("Quanto tempo leva para fazer um site?",
             "Depende do tamanho do site e do quanto já existe de material. A gente combina o prazo na primeira conversa, e o que mais pesa é o texto."),
            ("Preciso escrever o texto do site?",
             "Não. Você conta a sua história e explica os seus serviços, e a gente escreve. Você revisa tudo antes de publicar."),
            ("Depois de publicado, o site já aparece no Google?",
             "Não na mesma hora. O Google precisa ler e guardar cada página, e isso pode levar de alguns dias a algumas semanas, sem prazo fixo."),
        ],
    },
    {
        "slug": "drone-no-video-institucional-quando-faz-sentido",
        "data": "2026-11-15",
        "titulo": "Drone no vídeo institucional: quando a imagem aérea faz sentido",
        "desc": "Quando vale usar imagem de drone no vídeo da sua empresa, o que ela mostra melhor do alto e o que pode atrapalhar o voo no dia da gravação.",
        "servico": ("Vídeo sob encomenda", "/sob-encomenda"),
        "corpo": """
<p>Muita gente que encomenda um vídeo institucional pergunta se ele vai ter drone. A imagem aérea chama atenção e costuma agradar. Mesmo assim, ela só ajuda o filme quando mostra algo que a câmera no chão não alcança. Por isso, a gente decide pela história que o vídeo conta, na conversa que vem antes da gravação.</p>
<h2>O que o drone mostra que a câmera no chão não mostra</h2>
<p>O drone é uma pequena aeronave com câmera, controlada do chão. Lá de cima, ele mostra três coisas que ficam difíceis de ver de perto: o tamanho, o lugar e o caminho.</p>
<p>O tamanho fica claro quando a empresa ocupa um espaço grande, como um pavilhão de fábrica, um pátio cheio de caminhões ou uma plantação. Do chão, a câmera mostra só uma parte. Do alto, quem assiste entende de uma vez o tamanho da operação.</p>
<p>O lugar entra quando a paisagem faz parte de quem a empresa é. Aqui no Vale do Paranhana, uma imagem aérea mostra onde a empresa está e o que existe ao redor dela.</p>
<p>O caminho conta quando o vídeo acompanha um movimento: o caminhão saindo para a entrega, a obra que avança de um mês para o outro, a chegada até a sede pela estrada.</p>
<h2>Quando a imagem aérea faz sentido</h2>
<ul>
<li>Na fábrica ou na indústria, para mostrar o tamanho do pavilhão e do pátio.</li>
<li>Na escola, no clube ou no hotel, para mostrar a área inteira, com o prédio, a quadra e o espaço verde.</li>
<li>No loteamento, no condomínio ou na obra, para mostrar o terreno e o que fica perto dele.</li>
<li>Na empresa que nasceu e cresceu na cidade, quando o filme conta essa história e a cidade entra na imagem.</li>
<li>Na abertura do vídeo, para apresentar o lugar antes de entrar e mostrar as pessoas.</li>
</ul>
<h2>Quando o filme fica melhor sem drone</h2>
<p>Num consultório, numa loja pequena ou num escritório dentro de um prédio, o que interessa está do lado de dentro: as pessoas, o atendimento, o produto na mão. Uma imagem aérea do telhado não conta nada disso a quem assiste.</p>
<p>Nesses casos, o tempo do filme rende mais com quem fala e com as imagens de perto. A gente prefere usar esse tempo para mostrar a equipe trabalhando, o detalhe do produto e o rosto de quem atende.</p>
<h2>O que pesa no dia do voo</h2>
<p>O primeiro ponto é o tempo. Chuva e vento forte podem impedir o voo, então a imagem aérea depende de um dia de tempo firme.</p>
<p>O segundo ponto é o lugar. No Brasil, o voo de drone segue regras da ANAC, a Agência Nacional de Aviação Civil, e do DECEA, o órgão que controla o espaço aéreo. Perto de aeroportos, por exemplo, há restrições, e nem todo lugar pode receber o voo.</p>
<p>O terceiro ponto são as pessoas. Se a imagem vai mostrar funcionários no pátio ou alunos na quadra, vale avisar antes que o drone vai passar, para ninguém se assustar.</p>
<h2>Como o drone entra no filme</h2>
<p>A imagem aérea costuma entrar em poucos trechos do vídeo: na abertura, para apresentar o lugar, no meio, para mostrar o tamanho do que está sendo dito, e às vezes no fim. No resto do tempo, o filme segue com quem fala e com as imagens de perto.</p>
<p>Na edição, a gente coloca cada imagem aérea no trecho em que ela ajuda a explicar a fala. Por exemplo: se alguém conta que a empresa começou num galpão pequeno, a imagem do pavilhão de hoje vem logo depois e mostra o quanto ela cresceu.</p>
<h2>Na conversa antes da gravação</h2>
<p>Se você tem uma empresa em Igrejinha ou no Vale do Paranhana e está pensando num vídeo institucional, conte na primeira conversa o que o filme precisa mostrar. A partir disso, a gente diz se a imagem aérea ajuda a contar a sua história e em que trechos ela entra.</p>
""",
        "faq": [
            ("Todo vídeo institucional precisa de drone?",
             "Não. A imagem aérea ajuda a mostrar o tamanho da empresa, o lugar onde ela está ou um caminho. Quando o que interessa está do lado de dentro, como num consultório ou numa loja, o filme fica com as imagens de perto."),
            ("Dá para voar com chuva ou vento?",
             "Chuva e vento forte podem impedir o voo. Por isso, a imagem aérea depende de um dia de tempo firme."),
            ("Existe regra para voar com drone?",
             "Sim. No Brasil, o voo de drone segue regras da ANAC, a agência que cuida da aviação civil, e do DECEA, que controla o espaço aéreo. Perto de aeroportos, por exemplo, há restrições."),
        ],
    },
    {
        "slug": "como-se-preparar-para-gravar-roupa-fala-teleprompter",
        "data": "2026-11-01",
        "titulo": "Como se preparar para gravar: roupa, fala e teleprompter",
        "desc": "O que vestir, como falar e como funciona o teleprompter no dia da gravação. Um guia simples para se preparar para a sessão de vídeos do mês.",
        "servico": ("Acompanhamento mensal", "/acompanhamento"),
        "corpo": """
<p>O dia de gravação chega e aparecem as dúvidas: que roupa eu uso? E se eu travar? Como é falar com o teleprompter? A preparação é pequena. Os roteiros já estão prontos, a gente chega com a estrutura e monta tudo no seu espaço. O que fica com você são alguns cuidados simples: a roupa, a fala, o jeito de ler e o lugar da gravação.</p>
<h2>A roupa: a que você usa no trabalho</h2>
<p>A melhor roupa para o vídeo é a que você usa no dia a dia do seu trabalho. Se você atende de jaleco, grave de jaleco. Se a sua equipe usa uniforme, o uniforme já mostra quem você é. Quem assiste precisa reconhecer você quando entrar na sua loja ou no seu consultório.</p>
<p>Dois cuidados deixam a imagem melhor. Prefira tecido liso ou com estampa grande, porque listra fina e xadrez miúdo criam um efeito ondulado na imagem, e é difícil corrigir isso na edição. E escolha uma cor diferente da parede do fundo, para você não se misturar com o cenário.</p>
<p>Colar, pulseira e chaveiro que fazem barulho podem entrar no som. Se puder, deixe em casa nesse dia. Também vale levar uma segunda peça: os vídeos de uma sessão são publicados ao longo do mês, e trocar a camisa no meio da gravação ajuda a variar a imagem de um vídeo para o outro.</p>
<h2>A fala: do jeito que você explica para um cliente</h2>
<p>O roteiro é escrito do jeito que você fala, então não precisa mudar a voz nem usar palavra difícil. Fale como explica para um cliente na sua frente. O ritmo é o da conversa, um pouco mais devagar do que o normal, com uma pausa no fim de cada frase. Na tela, a pressa aparece mais do que ao vivo.</p>
<p>Se uma frase sair errada, pare e repita. Na edição, a gente escolhe a melhor versão de cada trecho, e o erro some. Ninguém precisa gravar um vídeo inteiro de uma vez só.</p>
<p>Ficar sem jeito nos primeiros minutos acontece com quase todo mundo. Com a repetição sem pressa e a orientação da gente durante a sessão, isso costuma passar.</p>
<h2>O teleprompter: ler olhando para a câmera</h2>
<p>O teleprompter é uma tela presa na frente da lente da câmera. O roteiro aparece nessa tela e vai passando enquanto você fala, então você não precisa decorar nada. E, como a tela fica na frente da lente, você lê olhando para quem vai assistir.</p>
<p>Um cuidado faz diferença: leia com o ritmo da sua fala, como se estivesse contando a coisa para alguém. Se alguma palavra do roteiro não é do seu jeito, avise a gente durante a sessão.</p>
<h2>Antes de ligar a câmera: ler em voz alta</h2>
<p>No dia, antes de começar, vale passar os olhos no roteiro e ler uma vez em voz alta, sem decorar. Você percebe a frase que trava na língua e o termo que não usaria, e avisa a gente antes de gravar. Ler o roteiro antes ajuda a fala a sair mais natural.</p>
<h2>O que a gente cuida no dia</h2>
<p>Câmera, iluminação profissional, microfone e teleprompter chegam com a gente, e a montagem é no seu espaço: consultório, loja, escritório ou fábrica. A sessão cabe em até quatro horas, da montagem ao desmonte. O que ajuda é reservar um canto tranquilo, de preferência sem gente passando atrás de você e sem ar-condicionado, geladeira ou máquina ligada por perto, porque o microfone capta o barulho.</p>
<h2>Um resumo para o dia</h2>
<ul>
<li>Vista a roupa que você usa no trabalho, lisa ou de estampa grande, numa cor diferente do fundo.</li>
<li>Deixe de lado o acessório que faz barulho.</li>
<li>Fale como explica para um cliente, um pouco mais devagar, com pausa entre as frases.</li>
<li>Se errar, pare e repita. A edição fica com a melhor versão.</li>
<li>No teleprompter, leia olhando para a câmera e no seu ritmo.</li>
<li>Reserve um canto tranquilo, sem barulho de ar-condicionado ou máquina e sem gente passando atrás.</li>
</ul>
<p>Se você tem uma empresa em Igrejinha ou no Vale do Paranhana e quer gravar os vídeos do mês sem decorar texto, a gente leva a estrutura até você e orienta a sua fala durante a sessão. Na primeira conversa, a gente explica o acompanhamento mensal, e o conjunto de serviços é definido na proposta.</p>
""",
        "faq": [
            ("Preciso decorar o roteiro?",
             "Não. O roteiro aparece no teleprompter, uma tela presa na frente da lente da câmera, e você lê olhando para quem vai assistir. Se uma frase sair errada, é só repetir."),
            ("Que roupa eu uso na gravação?",
             "A que você usa no trabalho, como o jaleco ou o uniforme. Prefira tecido liso ou de estampa grande, numa cor diferente do fundo, e deixe de lado o acessório que faz barulho."),
            ("E se eu ficar nervoso na frente da câmera?",
             "É comum nos primeiros minutos. O roteiro é escrito do jeito que você fala, a repetição é sem pressa, e a gente orienta a sua fala durante a sessão."),
        ],
    },
    {
        "slug": "video-vertical-ou-horizontal-site-instagram-youtube",
        "data": "2026-10-15",
        "titulo": "Vídeo vertical ou horizontal: qual usar no site, no Instagram e no YouTube",
        "desc": "Cada lugar mostra o vídeo de um jeito. Quando gravar em pé, quando gravar deitado e como um mesmo filme pode servir para o site, o Instagram e o YouTube.",
        "servico": ("Vídeo sob encomenda", "/sob-encomenda"),
        "corpo": """
<p>Antes de gravar um vídeo, vale responder uma pergunta simples: onde ele vai passar? O vídeo vertical, em pé, é o que enche a tela do celular. O vídeo horizontal, deitado, é o que combina com a tela do computador e da televisão. O mesmo filme pode aparecer bem num lugar e pequeno, com faixas pretas em volta, no outro. Por isso a escolha do formato vem antes da gravação.</p>
<h2>O vertical é o formato do celular</h2>
<p>O vídeo vertical tem a proporção de 9 por 16, parecida com a da tela do celular em pé. É o formato dos Reels e dos Stories do Instagram (os vídeos curtos em pé) e dos Shorts do YouTube (os vídeos curtos do canal). A pessoa não precisa virar o aparelho, e o vídeo ocupa a tela inteira enquanto ela passa o dedo de um conteúdo para o outro.</p>
<p>Quando um vídeo deitado é publicado nesses lugares, ele aparece como uma faixa no meio da tela, com espaço vazio em cima e embaixo. Ele fica pequeno, e quem aparece nele parece mais longe do que deveria. Quem passa o dedo costuma passar direto.</p>
<h2>O horizontal é o formato do computador e da televisão</h2>
<p>O vídeo horizontal tem a proporção de 16 por 9. É o formato dos vídeos longos do YouTube, da televisão e das apresentações em telão, e combina com a tela do computador. Num vídeo deitado cabe mais coisa no quadro: a pessoa que fala e o lugar em volta dela, a máquina inteira na fábrica, a fachada com a rua.</p>
<p>É também o formato que funciona quando o vídeo passa para várias pessoas ao mesmo tempo, como numa feira, numa recepção ou numa reunião com cliente. Uma apresentação na televisão da recepção, por exemplo, fica melhor com o vídeo deitado.</p>
<h2>E no site?</h2>
<p>No site, depende de onde a pessoa abre a página. No computador, o vídeo horizontal aproveita a largura da tela. No celular, o mesmo vídeo deitado aparece menor, mas continua bom de assistir.</p>
<p>O vídeo que apresenta a empresa no site, o institucional, costuma ser horizontal. Vídeos curtos e verticais também cabem no site, em espaços pensados para eles, como uma grade de trabalhos ou uma área com depoimentos. O nosso próprio site mostra os dois: os institucionais deitados e os Reels dos clientes em pé.</p>
<h2>Dá para usar o mesmo vídeo nos dois formatos?</h2>
<p>Dá, desde que isso seja pensado antes de gravar. O que decide é o enquadramento, que é o que aparece dentro do quadro. Um vídeo horizontal pode virar vertical se a parte importante da cena estiver no centro, porque as laterais vão ser cortadas. Se a pessoa que fala estiver num canto, ou se o produto ocupar a largura inteira, o corte para o vertical perde justamente o que interessa.</p>
<p>Por isso, na conversa que vem antes da gravação, a gente pergunta onde o vídeo vai ser usado, e o filme é entregue pronto nos formatos que você precisa.</p>
<h2>Um jeito simples de decidir</h2>
<ul>
<li>Se o vídeo vai para o Instagram, para os Stories ou para os Shorts do YouTube, grave em pé.</li>
<li>Se vai para um vídeo longo no YouTube, para uma feira, para a televisão da recepção ou para uma apresentação, grave deitado.</li>
<li>Se vai para o site, grave deitado o vídeo principal da empresa, e em pé o vídeo curto que vai para um espaço feito para ele.</li>
<li>Se o vídeo vai para mais de um lugar, avise antes da gravação.</li>
</ul>
<p>Se você está no Vale do Paranhana e quer um vídeo para a sua empresa, a gente conversa sobre onde ele vai passar antes de ligar a câmera. Essa resposta ajuda a decidir os formatos do seu vídeo.</p>
""",
        "faq": [
            ("Qual é o formato do Reels do Instagram?",
             "Vertical, na proporção de 9 por 16, parecida com a da tela do celular em pé. Os Stories e os Shorts do YouTube usam o mesmo formato."),
            ("Posso transformar um vídeo horizontal em vertical?",
             "Pode, cortando as laterais. Funciona quando a parte importante da cena está no centro do quadro, e por isso o ideal é decidir os formatos antes da gravação."),
            ("Em quais formatos o vídeo é entregue?",
             "A gente entrega o filme pronto nos formatos que você precisa. Por isso, na conversa antes da gravação, a gente pergunta onde ele vai ser usado."),
        ],
    },
    {
        "slug": "como-gravar-o-conteudo-do-mes-numa-sessao-so",
        "data": "2026-10-05",
        "titulo": "Como gravar os vídeos do mês numa sessão só",
        "desc": "Roteiro pronto, teleprompter e luz montada: como funciona a sessão mensal de gravação para quem tem pouco tempo e pouca vontade de aparecer em vídeo.",
        "servico": ("Acompanhamento mensal", "/acompanhamento"),
        "corpo": """
<p>Quem precisa aparecer nas redes costuma esbarrar em duas coisas: falta de tempo e desconforto com a câmera. Gravar um vídeo por dia, no intervalo entre um atendimento e outro, cansa e é difícil manter. O jeito que a gente encontrou foi juntar a gravação do mês inteiro numa sessão só.</p>
<h2>Antes da sessão, os roteiros ficam prontos</h2>
<p>O conteúdo do mês é planejado antes de qualquer gravação. A gente define os assuntos a partir do estudo do seu perfil, do seu mercado e dos seus concorrentes, e escreve um roteiro para cada vídeo. Os roteiros ficam prontos antes do dia combinado, e no dia você lê cada um no teleprompter.</p>
<h2>No dia, luz, câmera e teleprompter</h2>
<p>A sessão dura até quatro horas. A gente chega com câmera, iluminação profissional, microfone e teleprompter, monta tudo no seu espaço e grava um vídeo atrás do outro. O teleprompter é uma tela presa na frente da lente que mostra o roteiro enquanto você fala, então você lê olhando para a câmera e não precisa decorar nada.</p>
<p>Quando uma frase não sai do jeito que você queria, é só repetir. Na edição, a gente escolhe a melhor versão de cada trecho.</p>
<h2>Quantos vídeos saem de uma sessão</h2>
<p>Depende do plano e do tamanho de cada roteiro. A base é uma sessão que rende um conjunto de vídeos curtos para o mês, e o número exato a gente combina com você na conversa inicial.</p>
<h2>Depois da sessão</h2>
<p>Os vídeos vão para a edição, ganham a sua identidade visual e as legendas, e são publicados ao longo do mês nas suas redes, junto com os posts e os carrosséis. A gente cuida da publicação, e você fica livre para cuidar do seu negócio.</p>
<h2>E para quem não gosta de aparecer</h2>
<p>É comum ficar desconfortável nos primeiros minutos de gravação. O que ajuda é o roteiro escrito do jeito que você fala e a repetição sem pressa, até a frase sair natural. Quando faz sentido, o conteúdo também mostra a equipe, o produto ou o lugar, e não só você.</p>
""",
        "faq": [
            ("Preciso aparecer nos vídeos?",
             "Na maior parte dos casos, sim, porque quem confia em você quer ver você. A gente prepara o roteiro, liga o teleprompter e cuida da luz. Quando faz sentido, o conteúdo também mostra a equipe, o produto ou o lugar."),
            ("Onde a gravação acontece?",
             "No seu espaço: consultório, loja, escritório ou fábrica. A gente leva toda a estrutura de câmera, luz, microfone e teleprompter."),
            ("E se eu errar uma fala?",
             "É só repetir. Na edição, fica a melhor versão de cada trecho."),
        ],
    },
    {
        "slug": "ficha-da-empresa-no-google",
        "data": "2026-10-05",
        "titulo": "Ficha da empresa no Google: por que ela importa para quem atende na região",
        "desc": "A ficha do Google, o antigo Google Meu Negócio, é o que aparece no mapa da busca. O que manter atualizado nela e por que as avaliações pesam tanto.",
        "servico": ("Acompanhamento mensal", "/acompanhamento"),
        "corpo": """
<p>Quando alguém procura "ótica em Igrejinha" ou "oftalmologista em Novo Hamburgo", o Google costuma mostrar um mapa com algumas empresas, em cima dos resultados dos sites. Cada uma delas tem uma ficha, o Perfil da Empresa no Google, que muita gente ainda conhece pelo nome antigo: Google Meu Negócio.</p>
<p>Para quem atende numa cidade, essa ficha costuma ser a primeira impressão. Muita gente liga ou pede a rota direto dali, sem abrir o site.</p>
<h2>O que a ficha precisa ter</h2>
<ul>
<li>O nome igual ao da fachada.</li>
<li>O endereço e o horário certos, incluindo os horários de feriado.</li>
<li>Um telefone ou WhatsApp que alguém atende.</li>
<li>O endereço do site.</li>
<li>A categoria certa, porque ela é um dos principais sinais que o Google usa para decidir em quais buscas mostrar a empresa.</li>
<li>Fotos reais da fachada, do ambiente e da equipe.</li>
</ul>
<h2>As avaliações</h2>
<p>As avaliações são o que mais pesa para quem está escolhendo, e também ajudam a ficha a aparecer nas buscas. O jeito mais simples de conseguir avaliações é pedir: o próprio Google oferece um link que leva a pessoa direto para a tela de avaliar. O link pode ser enviado por WhatsApp aos clientes, convidando cada um a contar como foi a experiência.</p>
<p>Responder às avaliações também conta, inclusive às negativas. Uma resposta educada mostra a quem lê depois que a empresa escuta o cliente.</p>
<h2>Manter a ficha atualizada</h2>
<p>A ficha aceita postagens, parecidas com as das redes sociais. Uma novidade, um artigo novo do site ou um horário especial publicados ali mostram às pessoas que a empresa está ativa. Na Catarata Center, em Novo Hamburgo, cada artigo novo do blog também vira uma postagem na ficha.</p>
<h2>Quem cuida da ficha</h2>
<p>A ficha precisa ter um dono confirmado. O Google confirma isso de formas diferentes, conforme a empresa: por telefone, mensagem, e-mail ou um vídeo gravado na hora, mostrando a fachada e o interior. Depois disso, o dono pode dar acesso a outras pessoas, como a agência que cuida da comunicação, sem entregar a senha da conta.</p>
""",
        "faq": [
            ("O Google Meu Negócio ainda existe?",
             "Existe, com outro nome: Perfil da Empresa no Google. A ficha é a mesma, e quem é dono cuida dela pela própria busca do Google ou pelo app do Google Maps."),
            ("A ficha é paga?",
             "Não. Criar e manter a ficha é gratuito. O que o Google cobra são os anúncios, que são outra coisa."),
            ("Posso apagar uma avaliação negativa?",
             "Você não apaga, mas pode denunciar ao Google as avaliações que ferem as regras dele, como ofensa ou propaganda, e é o Google que decide se remove. Nos outros casos, o melhor caminho é responder com educação."),
        ],
    },
    {
        "slug": "o-que-um-site-precisa-para-aparecer-no-google",
        "data": "2026-10-05",
        "titulo": "O que um site precisa para aparecer no Google",
        "desc": "Por que um site novo pode passar semanas fora das buscas e o que ajuda o site a ser encontrado por quem procura empresas do Vale do Paranhana.",
        "servico": ("Criação de sites", "/sites"),
        "corpo": """
<p>Colocar um site no ar não garante que alguém vá encontrá-lo. O Google precisa primeiro visitar cada página, guardar o conteúdo e decidir para quais buscas ela serve. A gente viu isso de perto no nosso próprio site: em outubro de 2026, o Google tinha guardado só a página inicial do somosforster.com.br, e as páginas de cada serviço ainda não apareciam em nenhuma busca.</p>
<h2>O Google precisa saber que a página existe</h2>
<p>O Search Console é uma ferramenta gratuita do Google em que o dono confirma que o site é dele, envia a lista de páginas do site e acompanha quais delas já foram guardadas. Ele também permite solicitar uma nova visita às páginas. O Google pode encontrá-las por links em outros sites, mesmo sem esse envio.</p>
<h2>Cada página precisa dizer o que é e onde fica</h2>
<p>O Google lê o título e o texto de cada página para entender o assunto dela, e a descrição é o resumo que aparece embaixo do título na busca. Um título como "Início" não diz nada. "Criação de sites em Igrejinha e Vale do Paranhana" diz o serviço e a região, que é o que a pessoa digita na busca.</p>
<p>O mesmo vale para o texto: escrever o nome da cidade e das cidades vizinhas que a empresa atende ajuda o Google a mostrar o site para quem está perto.</p>
<h2>O site precisa abrir rápido no celular</h2>
<p>Boa parte de quem procura uma empresa está no celular, às vezes com sinal fraco. Um site que demora a abrir perde a pessoa antes da primeira linha, e o Google leva isso em conta. Por isso a gente faz sites com páginas enxutas, sem plataforma pesada.</p>
<h2>Conteúdo que responde às perguntas das pessoas</h2>
<p>Um site de poucas páginas tem menos assuntos para aparecer nas buscas. Quem procura no Google costuma digitar uma pergunta, como "quanto tempo leva" ou "como escolher", e um blog com artigos que respondem a essas perguntas dá mais formas de as pessoas chegarem ao site. Nos sites da Catarata Center e da Prisma Especialidades, em Novo Hamburgo, cada artigo do blog explica um assunto que os médicos já trataram nos vídeos do Instagram.</p>
<h2>Outros sites apontando para o seu</h2>
<p>Quando outro site coloca um link para o seu, o Google entende que o seu site merece confiança. A associação comercial da cidade e os sites de parceiros e fornecedores são bons primeiros lugares para ter esse link.</p>
<h2>Acompanhar os números</h2>
<p>O tempo para uma página aparecer nas buscas varia, assim como a posição que ela ocupa. O Search Console mostra quantas vezes o site apareceu no Google, quantos cliques recebeu e o que as pessoas buscaram antes de entrar. Nos clientes do acompanhamento mensal, esses números entram no relatório de cada mês.</p>
""",
        "faq": [
            ("Quanto tempo um site novo leva para aparecer no Google?",
             "Não existe prazo fixo. O Google pode levar de alguns dias a algumas semanas para visitar uma página. Solicitar a visita não garante que ela apareça nos resultados."),
            ("O que é o Search Console?",
             "É uma ferramenta gratuita do Google para o dono do site. Ela mostra quais páginas o Google já guardou, em quais buscas o site apareceu e quantas pessoas clicaram."),
            ("Preciso pagar para aparecer no Google?",
             "Não para aparecer nos resultados normais da busca. O que é pago são os anúncios, que aparecem marcados como patrocinados. Este artigo fala dos resultados normais."),
        ],
    },
    {
        "slug": "como-e-feito-um-video-institucional",
        "data": "2026-10-05",
        "titulo": "Como é feito um vídeo institucional, da primeira conversa à entrega",
        "desc": "As cinco etapas de um vídeo institucional e o que a sua empresa precisa preparar em cada uma, contadas por quem grava vídeo em Igrejinha, RS.",
        "servico": ("Vídeo sob encomenda", "/sob-encomenda"),
        "corpo": """
<p>Um vídeo institucional apresenta a sua empresa: quem é, o que faz e por que faz. Ele vai para o site, para apresentações a clientes, para feiras e para as redes, e costuma ficar em uso por anos. Por isso vale entender como ele é feito antes de encomendar. Este é o caminho que a gente segue em todo vídeo institucional que sai do ateliê, em Igrejinha.</p>
<h2>1. O briefing, a conversa que vem antes de tudo</h2>
<p>Antes de pensar em câmera, a gente conversa. A gente quer saber quem vai assistir ao vídeo, onde ele vai ser usado e o que a pessoa precisa entender quando ele terminar. Também levanta o que já existe: a história da empresa, fotos e vídeos antigos e as pessoas que podem aparecer.</p>
<p>Dessa conversa saem o tamanho do filme e o prazo, que a gente combina ali mesmo. Um vídeo para a recepção da empresa é diferente de um vídeo para uma feira, e o briefing é o que garante que o dia de gravação renda.</p>
<h2>2. O roteiro, aprovado antes da gravação</h2>
<p>Com o briefing em mãos, a gente escreve o roteiro e manda para você aprovar ou ajustar antes da sessão. Ele diz o que cada pessoa vai falar e quais imagens aparecem em cada trecho.</p>
<p>No dia, o roteiro vai para o teleprompter, uma tela presa na frente da câmera que mostra o texto enquanto a pessoa fala. Assim ninguém precisa decorar nada, e quem fala continua olhando para a lente.</p>
<h2>3. A sessão de gravação</h2>
<p>A gravação costuma caber numa sessão de até quatro horas, contando a montagem e o desmonte. A gente vai até a empresa com câmera, iluminação profissional, microfone e teleprompter. Quando a história pede, o drone entra para mostrar a fábrica, a sede ou o tamanho do que a empresa faz.</p>
<p>O que ajuda nesse dia: os ambientes arrumados, as pessoas que vão falar com a agenda livre no horário combinado e alguém da empresa acompanhando a equipe para indicar os espaços e responder às dúvidas.</p>
<h2>4. A edição</h2>
<p>Depois da gravação, a gente escolhe as melhores falas, monta a história e coloca, sobre cada trecho, as imagens que mostram o que está sendo dito. O filme sai com a identidade visual e o tom de voz da empresa.</p>
<h2>5. A entrega por link</h2>
<p>Com o filme pronto, você recebe um link para assistir, aprovar e baixar, nos formatos que você vai usar. Na página de vídeo sob encomenda estão dois institucionais que a gente fez: o dos 30 anos da Pelizzer Imóveis e o do Colégio Luterano Redentor.</p>
""",
        "faq": [
            ("Quanto tempo leva um vídeo institucional?",
             "A gravação costuma caber em uma sessão de até quatro horas. Antes dela vêm o briefing e o roteiro, e depois a edição e a sua aprovação por link. O prazo total a gente combina no briefing, de acordo com o tamanho do filme."),
            ("O roteiro está incluído?",
             "Sim. A gente conversa, escreve o roteiro e manda para você aprovar antes da sessão. No dia, o teleprompter mostra o texto para quem fala."),
            ("Onde posso usar o vídeo?",
             "No site, nas redes sociais, em apresentações para clientes, em feiras e em anúncios. A gente entrega o filme pronto nos formatos de que você precisa."),
        ],
    },
]
