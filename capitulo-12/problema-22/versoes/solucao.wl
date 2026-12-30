(* Problema 12.22 - Até Onde Sobe O Homem Na Escada *)

(* Dados *)
M = 15.0; m = 75.0; l = 4.0; mu = 0.4;
theta = 25 Degree;

(* Cálculo *)
d = M/m l (mu/Tan[theta] (1 + m/M) - 1/2);
f = (M l/2 + m d) Tan[theta]/l;

(* Resultado *)
Print["d = ", N[d, 4], " m"];
Print["atrito necessario = ", N[f, 4], " (= mu*(M+m) = ", N[mu (M + m), 4], ", em unidades de g)"];
