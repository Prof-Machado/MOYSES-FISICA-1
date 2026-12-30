(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.1 · Área Orientada *)

(* Dados *)
a = {2.04091912, -2.55566503, 0.41809885};
b = {-0.56776961, -0.45264929, -0.21559716};
c = {-2.01998613, -0.23193238, -0.86521308};

(* Áreas orientadas das quatro faces do tetraedro *)
s1 = -Cross[a, b]/2;
s2 = -Cross[b, c]/2;
s3 = -Cross[c, a]/2;
s4 = Cross[b - a, c - a]/2;

soma = s1 + s2 + s3 + s4;

(* Verificação de orientação (normais apontando para fora) *)
centro = (a + b + c)/4;
faces = {{{0, 0, 0}, a, b}, {{0, 0, 0}, b, c}, {{0, 0, 0}, c, a}, {a, b, c}};
normais = {s1, s2, s3, s4};
externas = And @@ Table[
   (normais[[k]].(Mean[faces[[k]]] - centro)) > 0, {k, 1, 4}];

(* Resultado *)
Print["soma = ", Chop[soma, 10^-9], "; todas externas: ", externas];
Print["(a) a x b = área orientada do paralelogramo"];
Print["(b) S1 + S2 + S3 + S4 = 0"];
