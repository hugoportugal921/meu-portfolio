# Hugo Portugal — Portfólio profissional

**[Acessar o portfólio](https://hugoportugal921.github.io/meu-portfolio/)**

Portfólio profissional de Hugo Portugal Vasconcelos, reunindo quatro projetos independentes que conectam engenharia metalúrgica, qualidade, saúde e segurança do trabalho, análise de dados e Business Intelligence.

## Projetos selecionados

| Projeto | Escopo |
| --- | --- |
| **LTQ Analytics** | Estudo aplicado a um Laminador de Tiras a Quente, com análise estatística, CEP, capabilidade, PFMEA, 5W2H e materiais para Power BI. |
| **Atlas BI** | Projeto de Business Intelligence com Power Query, modelo em estrela, medidas DAX, relatório PBIR e proposta de RLS por unidade. |
| **Qualidade em chapas de aço** | Análise exploratória de defeitos superficiais a partir da base pública Steel Plates Faults, do UCI Machine Learning Repository. |
| **SIGSST** | Protótipo de gestão de saúde e segurança do trabalho, com indicadores, inventário ilustrativo de riscos e acompanhamento de ações. |

## Demonstrações e materiais

- [LTQ Analytics — demonstração interativa](https://hugoportugal921.github.io/ltq-analytics-cep-fmea-powerbi/).
- [Atlas BI — prévia web](https://hugoportugal921.github.io/meu-portfolio/powerbi/) · [arquivos do projeto Power BI](projects/AtlasBI/).
- [Qualidade em chapas de aço — análise interativa](https://hugoportugal921.github.io/meu-portfolio/dados/qualidade/).
- [SIGSST — seção do projeto e demonstração](https://hugoportugal921.github.io/meu-portfolio/#sigsst).

## Premissas e limites

As demonstrações do LTQ Analytics, Atlas BI e SIGSST utilizam dados simulados. A análise de chapas de aço utiliza uma base pública da UCI. Cada página identifica as fontes, premissas e limitações relevantes.

A prévia web do Atlas BI reproduz indicadores em JavaScript; não é um relatório Power BI incorporado. A abertura e a execução nativa de M/DAX devem ser verificadas no Power BI Desktop. Publicação, permissões e atualização no Power BI Service dependem de uma conta e de um ambiente Microsoft de destino.

## Organização

- `docs/`: arquivos publicados pelo GitHub Pages, páginas de projetos e demonstrações.
- `projects/AtlasBI/`: arquivos PBIP/PBIR, modelo semântico, consultas Power Query, medidas DAX e documentação.

## Executar e verificar

Para executar o portfólio estático, use Node.js 20 ou superior. Não há dependências a instalar na raiz.

```sh
npm test
npm run build
npm start
```

Abra http://127.0.0.1:4173. No Windows, `iniciar.cmd` inicia o mesmo servidor.

## Publicação

O GitHub Pages publica a pasta `docs` da branch `main`. Os caminhos são compatíveis com o subdiretório `/meu-portfolio/`. O arquivo `.nojekyll` mantém a publicação estática.
