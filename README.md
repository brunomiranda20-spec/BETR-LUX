# BETR-LUX

**Planejamento inteligente de avaliações luminotécnicas utilizando LLMs, Behavior Trees e ROS 2.**

## 1. Sobre o projeto

O BETR-LUX é uma prova de conceito acadêmica desenvolvida no contexto da disciplina ESP004, do Instituto Federal da Bahia (IFBA).

O projeto investiga a utilização de Modelos de Linguagem de Grande Escala (LLMs) para apoiar o planejamento de avaliações de iluminância em ambientes internos, integrando interpretação de linguagem natural, processamento de medições e execução estruturada por meio de Árvores de Comportamento (Behavior Trees).

Seu desenvolvimento foi conceitualmente inspirado no BETR-XP-LLM, adaptando conceitos de integração entre LLMs e Behavior Trees ao domínio da avaliação luminotécnica.

## 2. Funcionalidades

- Interpretação de descrições de ambientes em linguagem natural utilizando Gemini.
- Sugestão de ambiente, método e parâmetros de medição.
- Consulta a um catálogo de ambientes e referências de iluminância baseado na NHO 11.
- Configuração manual ou assistida pelo LLM.
- Coleta de medições manuais ou por integração experimental com ROS 2.
- Cálculo da iluminância média e avaliação em relação à referência cadastrada.
- Apresentação de relatórios.
- Geração de mapas esquemáticos de distribuição da iluminância.
- Organização das etapas de processamento por meio de Behavior Trees.
- Medição automática do tempo de configuração para avaliação experimental.

## 3. Tecnologias utilizadas

- Python
- Google Gemini API (Google GenAI)
- py_trees
- ROS 2 Jazzy
- NumPy
- SciPy
- Matplotlib
- Jupyter Notebook

## 4. Organização do projeto

```text
BETR-LUX/
¦
+-- luminotecnica/
¦   +-- diagramas/
¦   +-- __init__.py
¦   +-- arvore_medicao.py
¦   +-- assistente_inteligente.py
¦   +-- assistente_medicao.py
¦   +-- avaliacao.py
¦   +-- catalogo_ambientes.py
¦   +-- cenarios.py
¦   +-- cenarios_normativos.py
¦   +-- comportamentos.py
¦   +-- comportamentos_normativos.py
¦   +-- configuracao_adaptativa.py
¦   +-- criterios_normativos.py
¦   +-- diagramas_nho11.py
¦   +-- executar.py
¦   +-- interpretacao.py
¦   +-- interpretacao_ambiente.py
¦   +-- mapa_iluminancia.py
¦   +-- metodologia_nho11.py
¦   +-- ros2_bridge.py
¦   +-- testar_adaptacao.py
¦   +-- testar_nho11.py
¦   +-- testar_robustez.py
¦
+-- ros2_demo/
¦   +-- receptor_lux.py
¦   +-- sensor_lux.py
¦
+-- BETR_LUX.ipynb
+-- requirements.txt
+-- README.md
```

## 5. Requisitos

Para executar o assistente principal:

- Python 3.
- Pip.
- Dependências listadas em `requirements.txt`.

Para utilizar a interpretação com Gemini:

- Chave de API do Gemini.
- Conexão com a internet.

Para reproduzir a integração experimental:

- ROS 2 Jazzy.
- Ambiente configurado para execução dos nós ROS 2.

O Jupyter Notebook é utilizado para consultar a documentação e os experimentos registrados.

## 6. Instalação

Clone o repositório:

```bash
git clone https://github.com/brunomiranda20-spec/BETR-LUX.git
```

Entre na pasta:

```bash
cd BETR-LUX
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 7. Configuração do Gemini

Para utilizar a interpretação de linguagem natural, configure uma chave de API do Gemini.

No PowerShell:

```powershell
$env:GEMINI_API_KEY="SUA_CHAVE_API"
```

Substitua `SUA_CHAVE_API` pela chave obtida no Google AI Studio.

A variável deve permanecer configurada no terminal utilizado para executar o sistema.

A configuração manual continua disponível sem a utilização da API Gemini.

**Atenção:** não publique sua chave de API no GitHub nem a inclua diretamente nos arquivos do projeto.

## 8. Execução do assistente

Com o ambiente virtual ativado e as dependências instaladas, execute:

```powershell
python -m luminotecnica.assistente_medicao
```

O assistente permite selecionar a configuração manual ou a interpretação assistida pelo Gemini.

Na modalidade assistida, o usuário descreve o ambiente em linguagem natural. O modelo apresenta sugestões que devem ser confirmadas pelo operador.

Após a configuração, o sistema solicita ou recebe as medições e encaminha os dados para a árvore de comportamento.

## 9. Arquitetura da Behavior Tree

A árvore de comportamento organiza as principais etapas da avaliação:

1. Verificação dos dados.
2. Cálculo dos resultados.
3. Avaliação da referência cadastrada.
4. Apresentação do relatório.
5. Geração do mapa de iluminância, quando aplicável.

A estrutura da árvore é previamente definida. O Gemini auxilia na interpretação e configuração dos dados, mas não realiza expansão dinâmica da árvore.

## 10. Integração experimental com ROS 2

O BETR-LUX possui integração experimental com ROS 2 Jazzy para aquisição de valores de iluminância.

Foram desenvolvidos dois nós:

- `sensor_lux.py`: publica valores simulados de iluminância no tópico `/betr_lux/iluminancia`, utilizando mensagens `Float32`.
- `receptor_lux.py`: recebe os valores publicados no tópico.

O módulo `ros2_bridge.py` conecta o assistente BETR-LUX ao ROS 2 e disponibiliza as medições recebidas para o processamento.

A integração foi testada em ambiente Windows com ROS 2 Jazzy.

Os valores utilizados nos testes são simulados por software e não representam medições obtidas por um luxímetro físico.

## 11. Notebook e experimentos

O arquivo `BETR_LUX.ipynb` reúne a documentação técnica, a arquitetura, os testes realizados e os resultados experimentais.

Entre os experimentos registrados estão:

- Interpretação de ambientes com Gemini.
- Identificação de métodos e parâmetros de medição.
- Aquisição de dados por ROS 2.
- Execução da Behavior Tree.
- Geração de mapas esquemáticos de iluminância.
- Comparação quantitativa entre configuração manual e configuração assistida pelo Gemini.

A avaliação quantitativa documenta cinco rodadas por modalidade, utilizando o tempo de configuração como métrica de comparação.

## 12. Limitações

O BETR-LUX é uma prova de conceito acadêmica e apresenta as seguintes limitações:

- A interpretação do Gemini depende da disponibilidade da API e de conexão com a internet.
- As sugestões do modelo precisam ser confirmadas pelo operador.
- A árvore de comportamento possui estrutura previamente definida e não implementa expansão dinâmica.
- O sensor ROS 2 utilizado nos experimentos é simulado por software.
- Os mapas de iluminância são esquemáticos e utilizam coordenadas predefinidas.
- A implementação contempla um recorte experimental dos métodos de avaliação.
- Os resultados não substituem avaliações profissionais realizadas com instrumentos físicos calibrados e procedimentos normativos completos.

## 13. Projeto de referência

O desenvolvimento foi conceitualmente inspirado no trabalho BETR-XP-LLM, de Styrud et al., sobre expansão de Árvores de Comportamento com LLMs para manipulação robótica.

Repositório original:

https://github.com/jstyrud/BETR-XP-LLM

O BETR-LUX adapta conceitos de integração entre LLMs e Behavior Trees para o planejamento de avaliações luminotécnicas, não reproduzindo integralmente o método original.

## 14. Finalidade acadêmica

Projeto desenvolvido para a disciplina ESP004, do Instituto Federal da Bahia (IFBA).