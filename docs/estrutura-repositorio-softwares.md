# Estrutura Recomendada para a Pasta de Programas

## Cenário atual observado

A biblioteca física hoje mistura:

- pastas por categoria
- softwares soltos na raiz
- instaladores sem contexto
- arquivos auxiliares misturados com executáveis

## Estrutura alvo

```text
Programas/
|-- programas_de_campo/
|   `-- pc400/
|       |-- Atual/
|       |-- Versoes_Anteriores/
|       |-- Documentacao/
|       |-- Staging/
|       |-- Metadata/
|       `-- README.md
|-- programas_dev_dados/
|-- programas_gerais/
`-- utilitarios/
```

## Finalidade de cada pasta

- `Atual`: instalador homologado vigente
- `Versoes_Anteriores`: cópias arquivadas para rollback
- `Documentacao`: PDFs, evidências, imagens e documentos locais
- `Staging`: área temporária para testar nova versão antes de homologar
- `Metadata`: arquivos auxiliares, inventário e registros

## Exemplo prático para PC400

O software deve possuir:

- descrição do programa
- documento de instalação
- documento de configuração
- site do desenvolvedor ou fonte oficial
- link ou processo de download
- versão homologada atual
- histórico das versões anteriores arquivadas
- fluxo de atualização antes de promover nova versão

## Regra operacional sugerida

1. Nova versão identificada no site do desenvolvedor.
2. Download feito para `Staging`.
3. Validação técnica e funcional.
4. Versão anterior movida para `Versoes_Anteriores`.
5. Nova versão promovida para `Atual`.
6. Documentação atualizada no portal e no Confluence.
