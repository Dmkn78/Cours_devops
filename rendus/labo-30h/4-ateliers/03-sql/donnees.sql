CREATE TABLE positions(instrument TEXT PRIMARY KEY, quantite INTEGER NOT NULL);
CREATE TABLE cours(instrument TEXT NOT NULL, date_cours TEXT NOT NULL, prix_centimes INTEGER NOT NULL,
                   PRIMARY KEY(instrument,date_cours));
INSERT INTO positions VALUES ('A',2),('B',3),('C',-1),('D',1);
INSERT INTO cours VALUES ('A','2026-12-29',9800),('A','2026-12-30',9850),
                         ('B','2026-12-29',10000),('B','2026-12-30',10125),
                         ('C','2026-12-30',9600);
