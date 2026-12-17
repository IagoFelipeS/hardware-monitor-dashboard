# Hardware Monitor Dashboard

Painel em tempo real de **CPU, GPU, memória e rede**, pensado para ficar aberto em tela cheia num segundo monitor.

![Preview do painel](docs/preview.png)

## Funcionalidades

- Medidores de uso de CPU, GPU e RAM com histórico dos últimos 2 minutos
- Temperatura com alerta visual (amarelo a partir de 70 °C, vermelho a partir de 85 °C)
- Clock e consumo (W) da CPU; VRAM e consumo da GPU
- Velocidade de download e upload da rede
- Relógio e data em português
- **Modo demonstração** automático quando os sensores não estão disponíveis
- Proteção contra marcação de tela: o conteúdo se desloca alguns pixels a cada 5 minutos

## Como funciona

```
LibreHardwareMonitor  ──(JSON :8085)──►  server.py (proxy :8000)  ──►  index.html (navegador)
```

- O **LibreHardwareMonitor** lê os sensores do hardware e expõe tudo em JSON pelo servidor web dele.
- O **`server.py`** (Python, só biblioteca padrão) serve a página e repassa o JSON, evitando o bloqueio de CORS do navegador.
- O **`index.html`** (HTML, CSS e JavaScript puro, sem framework) percorre a árvore de sensores, identifica cada componente e desenha os medidores em SVG e os gráficos em Canvas, atualizando a cada segundo.

O parser trata números no formato brasileiro e americano (`4.250,3` / `4,250.3`) e funciona com GPUs AMD, NVIDIA e Intel.

## Como rodar (Windows)

1. Baixe o [LibreHardwareMonitor](https://github.com/LibreHardwareMonitor/LibreHardwareMonitor/releases) e execute como administrador.
2. No menu, ative **Options → Remote Web Server → Run** (porta 8085).
   - Para mostrar a rede: **Options → Hardware → Network**.
3. Tenha o [Python 3](https://www.python.org/) instalado.
4. Execute o **`Iniciar.bat`**: ele sobe o servidor e abre o Chrome em tela cheia no segundo monitor.
   - Se o segundo monitor fica à esquerda, troque `1920,0` por `-1920,0` no `.bat`.
   - **Alt+F4** fecha o painel.

Para só ver o visual, abra o `index.html` direto no navegador: ele entra em modo demonstração.

## Tecnologias

HTML5 · CSS3 · JavaScript (SVG + Canvas API) · Python 3 (`http.server`) · LibreHardwareMonitor
