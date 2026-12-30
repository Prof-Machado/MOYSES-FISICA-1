(* Problema 1.9 - Populacao da Terra no ano 3000 *)

(* Dados *)
anoAtual = 2000; anoFuturo = 3000; periodoDuplicacao = 50;  (* anos *)
p0 = 5*^9;
rt = 6.37*^6;  (* m, raio da Terra *)

(* Calculo *)
n = Floor[(anoFuturo - anoAtual) / periodoDuplicacao];
p = p0 * 2^n;
a = 4 * Pi * rt^2;

(* Resultado *)
Print["duplicacoes = ", n];
Print["P = ", ScientificForm[N[p], 2], " pessoas (ordem 10^16)"];
Print["area por pessoa = ", N[a / p, 3], " m^2"];
