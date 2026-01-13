-- ==========================================
--  POPULARE TABELE DEMO
-- ==========================================

DELETE FROM BILETE;
DELETE FROM JOIN_PE;
DELETE FROM PACHETE;
DELETE FROM EVENIMENTE;

ALTER TABLE EVENIMENTE AUTO_INCREMENT = 1;
ALTER TABLE PACHETE AUTO_INCREMENT = 1;

-- ==========================================
INSERT INTO EVENIMENTE (ID_OWNER, nume, locatie, tip, descriere, numarLocuri) VALUES
(1, 'Tech Summit 2025', 'Iași', 'Conferință', 'Conferință despre tehnologii emergente', 200),
(2, 'MusicFest', 'Cluj', 'Concert', 'Festival de muzică alternativă', 5000),
(3, 'ArtExpo', 'București', 'Expoziție', 'Expoziție internațională de artă modernă', 1500);

-- ==========================================
INSERT INTO PACHETE (ID_OWNER, nume, locatie, descriere, numarLocuri) VALUES
(1, 'Tech Premium', 'Iași', 'Acces complet la toate prezentările și workshop-urile', 50),
(2, 'MusicPass', 'Cluj', 'Acces general la toate scenele', 100),
(3, 'ArtVIP', 'București', 'Acces VIP și tur ghidat la expoziție', 30);

-- ==========================================
INSERT INTO JOIN_PE (PachetID, EvenimentID) VALUES
(1, 1),  -- Pachet "Tech Premium" -> Tech Summit
(2, 2), -- Pachet "MusicPass" -> MusicFest
(3, 3),  -- Pachet "ArtVIP" -> ArtExpo
(2, 1);  -- Pachet "MusicPass" oferă și 10 locuri la Tech Summit
-- ==========================================
INSERT INTO BILETE (COD, PachetID, EvenimentID) VALUES
('BILET001', 1, NULL),
('BILET002', NULL, 1),
('BILET003', NULL, 2),
('BILET004', 2, NULL),
('BILET005', 3, NULL);
