# Padrão de Documentação Técnica

## Tipos documentais

- `CAT-SW`: ficha técnica de software
- `PROC`: procedimento operacional
- `RUNBOOK`: resposta técnica para incidente ou falha
- `KB`: base de conhecimento com linguagem objetiva
- `STD`: padrão ou diretriz de TI

## Nomenclatura recomendada

```text
CAT-SW - PC400 - Instalação e Configuração
RUNBOOK - PC400 - Falha de Comunicação
PROC - Solicitação de Acesso ao S3 Browser
STD - Versionamento de Instaladores Homologados
```

## Metadados mínimos

- Status: `Rascunho`, `Em revisão`, `Publicado`, `Obsoleto`
- Criticidade: `Alta`, `Média`, `Baixa`
- Área dona
- Responsável
- Última revisão
- Próxima revisão

## Qualidade mínima por página

- Objetivo claro
- Escopo definido
- Contexto operacional
- Repositório do instalador
- Versão homologada
- Dependências
- Instalação e configuração
- Validação
- Troubleshooting
- Escalonamento

## Regra para credenciais e segredos

- Nao registrar senha, token, chave privada ou segredo em texto aberto
- Documentar owner, perfil, aprovacao, validade e revogacao do acesso
- Referenciar fonte segura para consulta controlada do segredo
- Tratar pagina com credencial exposta como incidente de governanca
