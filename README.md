# Treino da Mamãe

App de treino de academia com duas opções de semana (tranquila, 6 dias, ou corrida, 3 dias), animação de cada exercício e marcação das séries.

O app funciona de dois jeitos:

| | Como instalar |
|---|---|
| **iPhone** | Pelo site do app (GitHub Pages), adicionando à Tela de Início |
| **Android** | Pelo arquivo `.apk` da página **Releases**, ou pelo site, igual ao iPhone |

Tudo é gerado automaticamente pelo GitHub a cada envio para a branch `main`.

## Colocar no GitHub (uma vez só)

1. Crie um repositório novo e **público** chamado `treino-da-mamae` em github.com/new (sem README).
2. Envie todos os arquivos desta pasta, incluindo a pasta `.github`. Pelo site: **Add file → Upload files**, arraste o conteúdo da pasta e clique em **Commit changes**.
3. Em **Settings → Pages**, em *Source*, escolha **GitHub Actions**.
4. Abra a aba **Actions** e espere os dois processos ficarem verdes (uns 5 minutos). Se o do site falhar na primeira vez, clique nele e em **Re-run all jobs** depois do passo 3.

## Instalar no iPhone

1. Abra `https://thurbinado.github.io/treino-da-mamae/` no **Safari**.
2. Toque em **Compartilhar** (quadrado com seta) → **Adicionar à Tela de Início**.
3. O ícone aparece na tela e o app abre em tela cheia, como um app normal.

## Instalar no Android

**Opção 1 (APK):** no celular, abra a página **Releases** do repositório, baixe `TreinoDaMamae.apk`, abra o arquivo e toque em **Instalar**. Se aparecer aviso, permita instalar apps dessa fonte.

**Opção 2 (site):** abra o mesmo endereço do iPhone no Chrome → menu ⋮ → **Adicionar à tela inicial** / **Instalar app**.

## Atualizar o app

Edite `www/index.html` e envie para o GitHub. O site atualiza sozinho e um APK novo aparece em Releases.

## Estrutura

- `www/index.html`: o app inteiro (telas, exercícios, animações)
- `www/manifest.webmanifest` e `www/sw.js`: deixam o app instalável e funcionando sem internet
- `capacitor.config.json`: configuração do app nativo (Capacitor)
- `.github/workflows/`: geração automática do APK e do site
- `scripts/android-icons.py`: aplica o ícone no app Android

## App nativo para iPhone (opcional)

Para publicar na App Store ou no TestFlight é preciso um Mac com Xcode e uma conta Apple Developer (US$ 99/ano). Com isso: `npm install`, `npx cap add ios` e `npm run ios`.
