# pba-victoryroad

O **[PBA](https://thedaigan.itch.io/pba)** (P- Battle Advanced), jogo de fã feito por **The Daigan** em Godot 4.7,
rodando em consoles desbloqueados: **PS5** e **Nintendo Switch 1**. Aqui ficam os programas prontos, o **PK Builder**
de cada console, que pegam a sua cópia do jogo e geram a versão para o console. Projeto pessoal, sem fins lucrativos.

> **Nenhum arquivo daqui traz o jogo nem o código dele.** O jogo você baixa na página do autor.

## Downloads

Em **[Releases](https://github.com/omanobr/pba-victoryroad/releases/latest)** a versão mais recente traz sempre o
PK Builder atual de cada console:

| Arquivo | Console | Precisa de |
|---|---|---|
| `PBA-<versão>-PS5.zip` | PS5 | kstuff (ou etaHEN), ShadowMountPlus e um servidor FTP (ou pendrive) |
| `PBA-<versão>-NSW.zip` | Nintendo Switch 1 | Atmosphère e hbmenu |

Os dois rodam no **Windows** e usam o jogo **para Windows**. Versões de teste aparecem como *pre-release*, só com o
arquivo do console em teste; a versão normal continua sendo a marcada como *Latest*.

## O jogo original

**PBA** (P- Battle Advanced), de **The Daigan** (Daigan Games): **https://thedaigan.itch.io/pba**

Um RPG de fã em 3D (HD-2D), com batalhas em tempo real. A página do itch.io tem versões para Windows, macOS, Linux e
Android ("pague quanto quiser"). Todo o mérito do jogo é do autor: este projeto só faz a versão de Windows rodar nos
consoles. Baixe o jogo na página dele e, se gostar, apoie por lá. Os nomes e as marcas do jogo original pertencem
aos seus donos; nem o jogo de fã nem este projeto são oficiais.

## PS5: tutorial rápido

**Você precisa de:** um PS5 desbloqueado com kstuff (ou etaHEN) e o **ShadowMountPlus**; um servidor FTP no PS5 na
porta 2121 (o ftpsrv, por exemplo) ou um pendrive; o jogo **para Windows**.

**No PC:**
1. Baixe o `PBA-<versão>-PS5.zip` e extraia. A pasta `runtime` tem que ficar ao lado do `PK Builder PS5.exe`.
2. Abra o **PK Builder PS5.exe**.
3. **1 · Jogo**: **Pasta…** (a pasta onde está o `.pck` do jogo) ou **Arquivo…** (o `.pck` ou o `.zip` baixado). O
   programa confere se é o jogo certo e se a versão é compatível.
4. **2 · Formato**: **Pasta do título** (o jeito mais simples por FTP) ou **Imagem `.ffpfsc`** (um arquivo só,
   comprimido; dá para levar por pendrive). Marque **Tradução para o português** se quiser falas e menus traduzidos.
5. **3 · Pasta de saída**: onde o resultado é gravado.
6. **4 · Enviar para o PS5** (opcional): marque, digite o IP do PS5 e clique em **Testar conexão**.
7. Clique em **Gerar para PS5**.

**Sem o envio automático**, copie o resultado para `/data/homebrew/` no PS5 (cada saída traz um `LEIA-ME.txt`):
- pasta: a pasta `PPSA16261-…/` inteira, e depois dê permissão 777 ao `eboot.bin` e ao `sce_module/libc.prx` (sem
  isso o PS5 mostra o erro CE-107750-0; o envio do PK Builder já faz isso);
- imagem: o arquivo `.ffpfsc`, por FTP ou pendrive, sem ajustar permissões.

**No PS5:** o ShadowMountPlus põe o jogo na tela inicial; abra como qualquer jogo. Durante o jogo,
**touchpad (lado direito) + R3** abre o menu "Opções do PS5" (contador de FPS, frame generation).

**Versão nova do jogo ou do PK Builder:** gere de novo do mesmo jeito e envie por cima. Os saves ficam em
`/data/GodotPS5/userdata/` e não são apagados. O `LEIA-ME.md` dentro do zip explica o resto (online, klog, linha de
comando).

**Estado:** o jogo roda num PS5 Pro (firmware 13.60, kstuffNG, ShadowMountPlus) pelo Vulkan desde 2026-12-01. As
novidades de cada versão são testadas no PC, com a mesma engine compilada para Linux; as notas da release dizem o
que ainda não foi visto no console.

## Switch: tutorial rápido

**Você precisa de:** um Nintendo Switch 1 desbloqueado, com o [Atmosphère](https://github.com/Atmosphere-NX/Atmosphere)
e o [hbmenu](https://github.com/switchbrew/nx-hbmenu); ~0,7 GB livres no cartão SD; o jogo **para Windows** (a pasta
com o `.exe` e o `.pck`). Internet não é necessária.

**No PC:**
1. Baixe o `PBA-<versão>-NSW.zip` e extraia **a pasta inteira**: a pasta `runtime\switch`, com os motores do Switch,
   tem que ficar ao lado do programa.
2. Abra o **`PK Builder.exe`**. Não precisa instalar nada.
3. **Painel 1:** escolha a **pasta do jogo** (ou o `.pck`). O programa confere o jogo e mostra a versão. Avisos (⚠)
   são normais (o Discord e o online do PC não funcionam no console); só um erro (✖) impede a geração.
4. **Opções:** deixe marcada **Incluir a versão Vulkan (recomendado)** e marque **Tradução para o português** se
   quiser falas e menus traduzidos (os nomes de golpes, itens, tipos e lugares ficam em inglês).
5. Clique em **Gerar para Switch**. Leva segundos.
6. Ponha o cartão SD no PC e clique em **Copiar para o cartão SD…**, escolhendo a **raiz** do cartão (ex.: `E:\`).
   Também dá para copiar à mão a pasta `switch` gerada para a raiz do cartão.

No cartão fica `sdmc:/switch/<jogo>/` com o `.nro` (o que o hbmenu abre; passa sozinho para o Vulkan), o `.vulkan`,
o `.pck` e o `pk_traducao.json`; a pasta `dados/` (saves, opções, cache de shaders) o jogo cria e nunca é apagada.

**No Switch:**
- Abra o hbmenu em **modo título**: segure **R** ao abrir qualquer jogo instalado e escolha o jogo. Pelo álbum falta
  memória.
- **Primeira abertura no Vulkan:** a tela fica preta por alguns minutos enquanto os shaders compilam. Das próximas
  vezes, abre direto.
- **L3 + R3 juntos** abre o menu de opções: contador de FPS, resolução do 3D (com FSR 1), limite de 30 FPS, Vulkan ou
  OpenGL na próxima abertura.
- Algum problema: os logs ficam ao lado do `.nro`.

**Versão nova do jogo:** escolha a pasta nova no PK Builder, **Gerar para Switch** e **Copiar para o cartão SD…**. O
`.nro`, o `.vulkan`, o `.pck` e o `pk_traducao.json` são trocados juntos; a pasta `dados/`, com os saves, fica. Com a
tradução, falas novas daquela versão aparecem em inglês até serem traduzidas. Um PK Builder novo só é preciso quando
sai uma release nova aqui.

**Estado:** testado no PC, com a mesma engine nas configurações do Switch; ainda não visto num Switch. Os logs ao lado
do `.nro` (`<jogo>.log` e `<jogo>.vulkan.log`) ajudam.

## Como foi feito

Os dois ports são feitos com a Godot 4.7.2 (a mesma versão do jogo) e uma plataforma de console para cada um: no
PS5, Vulkan pelo driver RADV do Mesa portado pelo mihawk-99; no Switch, o port godot-switch-nro (OpenGL e Vulkan pelo
NVK). O jogo não é recompilado: o PK Builder junta a engine pronta do console com o `.pck` que você baixou, mais
ícone, opções e, se quiser, a tradução para o português. O trabalho de cada console (engine, patches, testes) fica em
repositórios próprios; aqui só chegam as builds, publicadas por `scripts/publish.py`.

## Créditos

Este projeto só existe porque muita gente publicou o que fez. Obrigado a todos.

**O jogo**
- **[PBA](https://thedaigan.itch.io/pba)** (P- Battle Advanced), de **The Daigan** (Daigan Games).

**Engine**
| Projeto | De | Usado para |
|---|---|---|
| [Godot Engine](https://github.com/godotengine/godot) | Godot Engine contributors | a engine nos dois consoles (4.7.2, MIT) |
| [PS5_Godot](https://github.com/Yahballon/PS5_Godot) | Yahballon | base da plataforma PS5 (controle, áudio, arquivos, `.pck`) |
| [tmp_lap](https://github.com/Yahballon/tmp_lap), [PS5-DevBridge](https://github.com/Yahballon/PS5-DevBridge) | Yahballon | receita e SDK do build de referência do PS5_Godot |
| [PS5_Vulkan](https://github.com/mihawk-99/PS5_Vulkan), [PS5_Mesa](https://github.com/mihawk-99/PS5_Mesa) | mihawk-99 (fork do [Mesa](https://mesa3d.org)) | driver Vulkan RADV no PS5, toolchain e receita do título |
| [PS5_PayloadSDK](https://github.com/mihawk-99/PS5_PayloadSDK) | mihawk-99 (fork do [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk)) | SDK e camada de plataforma do título PS5 |
| [PS5_MihawkGen](https://github.com/mihawk-99/PS5_MihawkGen) | mihawk-99 | frame generation no PS5 |
| [godot-switch-nro](https://github.com/calosguilherme/godot-switch-nro) | calosguilherme | o port da Godot 4 para o Switch (`.nro`, OpenGL e Vulkan) |
| Port da Godot 3.5 para o Switch | [Stary2001](https://github.com/Stary2001), [cpasjuste](https://github.com/cpasjuste) | referência do godot-switch-nro para as partes do console |
| [devkitPro](https://github.com/devkitPro) ([libnx](https://github.com/switchbrew/libnx), [switch-tools](https://github.com/switchbrew/switch-tools)) | devkitPro, switchbrew | compilador, biblioteca e ferramentas do Switch |
| [mesa-switch](https://github.com/danfromtico/mesa-switch) | danfromtico | o driver Vulkan NVK do Switch |
| [LLVM / Clang](https://github.com/llvm/llvm-project) | LLVM project | compiladores do PS5 |

**Online (PS5)**
| Projeto | De | Usado para |
|---|---|---|
| [libdatachannel](https://github.com/paullouisageneau/libdatachannel), [libjuice](https://github.com/paullouisageneau/libjuice) | paullouisageneau | WebRTC (canais de dados, ICE/STUN) |
| [usrsctp](https://github.com/sctplab/usrsctp) | sctplab | SCTP do WebRTC |
| [plog](https://github.com/SergiusTheBest/plog) | SergiusTheBest | log da libdatachannel |
| [webrtc-native](https://github.com/godotengine/webrtc-native) | Godot Engine | a cola entre a Godot e a libdatachannel |
| [Mbed TLS](https://github.com/Mbed-TLS/mbedtls) | Mbed TLS | TLS e DTLS (dentro da Godot) |
| [shadPS4](https://github.com/shadps4-emu/shadPS4) | shadPS4 | consulta aos protótipos do resolvedor de nomes do console |

**PK Builder**
| Projeto | De | Usado para |
|---|---|---|
| [Python](https://www.python.org) 3.14 | Python Software Foundation | os dois PK Builders |
| [PyInstaller](https://github.com/pyinstaller/pyinstaller) | PyInstaller | os `.exe` |
| [Pillow](https://github.com/python-pillow/Pillow) | Pillow contributors | ícones e telas de abertura |
| [MkPFS](https://github.com/PSBrew/MkPFS) | PSBrew | imagens `.ffpfsc` do PS5 |
| [bc7enc_rdo](https://github.com/richgel999/bc7enc_rdo) | richgel999 | fundo da tela inicial do PS5 em BC7 |
| [DejaVu Fonts](https://github.com/dejavu-fonts/dejavu-fonts) | DejaVu | fonte reserva dos símbolos dos botões |
| [GDRE Tools](https://github.com/GDRETools/gdsdecomp) | GDRETools | estudar o `.pck` e o bytecode do jogo |
| [Docker](https://www.docker.com), [WSL](https://learn.microsoft.com/windows/wsl/), [SCons](https://scons.org), [GitHub Actions](https://github.com/features/actions) | | compilar as engines e publicar as builds |

**Nos consoles** (do usuário; não vêm nos zips)
- PS5: [ShadowMountPlus](https://github.com/drakmor/ShadowMountPlus) (drakmor), [kstuff](https://github.com/EchoStretch/kstuff)
  (EchoStretch), [ftpsrv](https://github.com/ps5-payload-dev/ftpsrv) e [klogsrv](https://github.com/ps5-payload-dev/klogsrv)
  (ps5-payload-dev).
- Switch: [Atmosphère](https://github.com/Atmosphere-NX/Atmosphere) e [nx-hbmenu](https://github.com/switchbrew/nx-hbmenu).

**Referências** (anotações e soluções que guiaram o port do PS5)
- [haloce-nx](https://github.com/nx-mod/haloce-nx) (`PS5_FINDINGS.md`): gerar e assinar o `eboot.bin`, memória de um título.
- [PS5_Longshot_Plus](https://github.com/groovy2312/PS5_Longshot_Plus): `param.json` e a decisão pela rota Vulkan.
- [unofficial-stremio-ps5-port](https://github.com/Sp9nky/unofficial-stremio-ps5-port): app OpenGL + `.ffpfsc` + ShadowMountPlus.
- [playden-ps5](https://github.com/leolobato/playden-ps5): o erro CE-107750-0 (permissões pelo FTP).

Feito com a ajuda do [Claude Code](https://claude.com/claude-code). As licenças do que vai dentro de cada zip vêm
nele: no do PS5, nos arquivos `LICENSE-*`; no do Switch, na pasta `licenses/` (Godot, godot-switch-nro, libnx, Mesa).

## Publicação

O workflow **Publicar as builds** (`.github/workflows/publish.yml`) roda a cada hora e pode ser disparado à mão
(Actions > Publicar as builds > Run workflow). Ele usa o segredo `PBA_READ_TOKEN`, um token *fine-grained* que só lê
os repositórios onde as builds são feitas; sem ele, não faz nada. Um zip que traga qualquer coisa que não é pública
não é publicado. O texto de cada release vem das notas das builds: as de todas as versões que saíram desde a última
release daqui, e um console sem mudança aparece como "sem mudança", com as notas recolhidas.
