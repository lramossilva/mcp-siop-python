# Cliente Python para o MCP-SIOP

Exemplo de consulta ao orçamento federal com o servidor MCP-SIOP da Secretaria de Orçamento Federal (SOF). O [`test.py`](test.py) é o cliente Python do teste original: inicia o servidor local via `stdio`, lista as ferramentas e consulta a execução de 2025 do Ministério da Saúde. Este projeto não é uma publicação oficial da SOF.

## Rodar o teste

1. Instale o [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Baixe o arquivo `siop_mcp-0.3.0-py3-none-any.whl` pelo [guia oficial do MCP-SIOP](https://www.gov.br/orcamentofederal/pt-br/central-de-dados-e-paineis/mcp-siop/instalacao-mcp-siop). Guarde o arquivo sem descompactar na pasta que contém a pasta deste repositório, não dentro dela.
3. Abra o terminal na raiz do repositório e execute:

```sh
uv run --no-project --isolated --python 3.12 --with ../siop_mcp-0.3.0-py3-none-any.whl python test.py
```

Há uma implantação local: você prepara o ambiente na sua máquina e executa o servidor ali. Não precisa desenvolver nem codificar o servidor. O `uv` instala o pacote oficial da SOF em um ambiente isolado, sem instalar `siop-mcp` globalmente. O cliente inicia esse servidor na sua máquina e conversa com ele por `stdio`. O que está online são as fontes de dados públicos do SIOP: o servidor local precisa de internet para consultá-las. O exemplo não requer conta nem chave do SIOP. A pasta `cache-test/` é criada localmente e não precisa entrar no Git.

O terminal mostra `HANDSHAKE` (a sessão abriu), `TOOLS` (as ferramentas disponíveis) e `RESULT` (a resposta da consulta em JSON). A consulta original cobre o Ministério da Saúde como um todo, não só vacinação.

## Reproduzir o recorte de imunobiológicos

Em uma cópia local de `test.py`, substitua a linha que começa com `r=await c.call_tool(...)` pelo trecho abaixo, mantendo a indentação da linha original. Rode a cópia com o mesmo comando, trocando o nome do script. O exemplo detalha a ação `20YE` no Fundo Nacional de Saúde (`36901`) e pede os planos orçamentários:

```python
r = await c.call_tool(
    "siop_detalhar_acao",
    {
        "exercicio": 2025,
        "acao": "20YE",
        "uo": "36901",
        "incluir_planos_orcamentarios": True,
    },
)
print("RESULT", r.model_dump_json(), flush=True)
```

No resultado, procure o plano orçamentário `0002`. A classificação orçamentária registra aquisição e distribuição de imunobiológicos e insumos. O recorte não separa vacinas de todos os demais itens, não diz quantas doses foram aplicadas e não liga cada pagamento à entrega em um município. Os [dados de doses aplicadas do PNI](https://dadosabertos.saude.gov.br/dataset/doses-aplicadas-pelo-programa-nacional-de-imunizacoes-pni-2025) são de outra base. Colocar os dois resultados lado a lado não basta para calcular quanto custou a dose que chegou a um município.

O servidor é desenvolvido e distribuído pela SOF. Este repositório contém apenas o cliente de exemplo e estas instruções; baixe o servidor pelo guia oficial acima.
