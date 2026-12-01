PRAGMA foreign_keys = ON;

INSERT INTO category (categoryId, categoryName, categoryImage) VALUES
(1, 'Biographies', 'biographies-category.jpg'),
(2, 'Learn to Play', 'learn-to-play-category.jpg'),
(3, 'Music Theory', 'music-theory-category.jpg'),
(4, 'Scores and Collections', 'scores-and-collections-category.jpg');

INSERT INTO book (bookId, categoryId, title, author, isbn, price, image, readNow) VALUES
(1, 1, 'Beethoven: Anguish and Triumph', 'Jan Swafford', '9780618054749', 24.99, 'beethoven.gif', 1),
(2, 1, 'Lady Gaga: Applause', 'Annie Zaleski', '9781250203564', 19.99, 'lady-gaga.jpg', 0),
(3, 1, 'Duke: A Life of Duke Ellington', 'Terry Teachout', '9781594036682', 21.99, 'ellington.jpg', 0),
(4, 1, 'Clapton: The Autobiography', 'Eric Clapton', '9780767920551', 18.99, 'clapton.jpg', 0),
(5, 2, 'Hal Leonard Guitar Method Book 1', 'Will Schmid', '9780793523054', 14.99, 'guitar.jpg', 1),
(6, 2, 'Alfred''s Basic Adult Piano Course Lesson Book 1', 'Willard A. Palmer', '9780882846163', 16.99, 'piano.jpg', 1),
(7, 3, 'Music Theory for Dummies', 'Michael Pilhofer', '9781119575528', 22.99, 'theory.jpg', 1),
(8, 4, 'The Real Book: Volume I (C Edition)', 'Hal Leonard Corp.', '9780634060380', 39.99, 'scores.jpg', 0),
(9, 2, 'Guitar For Dummies', 'Mark Phillips', '9781119293354', 24.99, 'guitar-dummies.jpg', 0),
(10, 3, 'The Jazz Theory Book', 'Mark Levine', '9781883217044', 42.00, 'jazz-theory.jpg', 1),
(11, 3, 'Tonal Harmony', 'Stefan Kostka', '9780078025143', 89.99, 'tonal-harmony.jpg', 0),
(12, 4, 'The Well-Tempered Clavier: Books I and II, Complete', 'Johann Sebastian Bach', '9780486245324', 24.95, 'bach-wtc.jpg', 0),
(13, 4, 'Complete Piano Sonatas, Volume I', 'Ludwig van Beethoven', '9780486231341', 29.95, 'beethoven-sonatas.jpg', 1);
