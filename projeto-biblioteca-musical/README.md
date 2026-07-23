 Sistema de Gestão de Biblioteca Musical e Partituras

Este é um projeto de banco de dados relacional profissional desenvolvido em MariaDB/MySQL para gerenciar uma biblioteca musical, focado na organização eficiente de artistas, músicas e seus respectivos arquivos físicos de partituras (PDFs).

Decisões de Arquitetura e Modelagem

Para demonstrar boas práticas de engenharia de software e padrões de mercado, a estrutura foi normalizada para evitar redundância de dados:

1.Relacionamento Muitos-para-Muitos (N:M): Implementado através da tabela intermediária `musica_artista`. Isso permite que uma música tenha múltiplos compositores/bandas associados de forma escalável.
2. Integridade Referencial (`ON DELETE CASCADE`): Configurado nas chaves estrangeiras. Se uma música for deletada do sistema, todas as partituras vinculadas a ela são limpas automaticamente, evitando dados órfãos.
3. Performance com Índices: Criação de índices estruturados (`idx_musicas_titulo` e `idx_artistas_nome`) para garantir consultas ultrarrápidas mesmo com milhões de registros.
4. Armazenamento de Arquivos Profissional: O banco armazena apenas o caminho absoluto (`VARCHAR`) dos arquivos no servidor, mantendo o banco de dados leve, rápido e performático, seguindo o padrão de grandes plataformas.

Tecnologias Utilizadas

Banco de Dados: MariaDB / MySQL
Ambiente: Linux Kali
IDE: Visual Studio Code

 Como Executar o Projeto

1. Clonar o repositório e criar a estrutura (Schema)
```bash
sudo mariadb -u root -p < sql/01_schema.sql
```2. Popular o banco com dados de teste reais (Seed)
```bash
sudo mariadb -u root -p < sql/02_seed.sql
```

 3. Exemplo de Consulta Avançada (Relatório)
```sql
SELECT 
    m.titulo AS 'Música',
    a.nome AS 'Banda/Artista',
    p.instrumento AS 'Instrumento',
    p.caminho_arquivo AS 'Localização do PDF'
FROM musicas m
INNER JOIN musica_artista ma ON m.id = ma.musica_id
INNER JOIN artistas a ON ma.artista_id = a.id
INNER JOIN partituras p ON m.id = p.musica_id;
```

