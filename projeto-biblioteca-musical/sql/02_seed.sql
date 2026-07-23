
INSERT INTO artistas (nome, nacionalidade, data_nascimento) VALUES 
('Eurythmics', 'Britânica', '1980-01-01'),
('Linkin Park', 'Americana', '1996-01-01');

INSERT INTO musicas (titulo, genero, ano_lancamento, tom_original) VALUES 
('Sweet Dreams', 'Synth-pop', 1983, 'Ré menor'), 
('In The End', 'Nu Metal', 2001, 'Ré menor'), 
('Numb', 'Nu Metal', 2003, 'Fá Sustenido Menor');

INSERT INTO musica_artista (musica_id, artista_id) VALUES 
(1, 1), 
(2, 2),
(3, 2);

INSERT INTO partituras (musica_id, instrumento, formato, caminho_arquivo) VALUES 
(1, 'Piano', 'PDF', '/home/dorival/projeto-biblioteca-musical/arquivos_partituras/Eurythmics-Sweet-Dreams.pdf'),
(2, 'Piano', 'PDF', '/home/dorival/projeto-biblioteca-musical/arquivos_partituras/Linkin-Park-Numb.pdf'),
(3, 'Piano', 'PDF', '/home/dorival/projeto-biblioteca-musical/arquivos_partituras/Linkin-Park-In-The-End.pdf');


