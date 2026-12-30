(* Problema 6.12 - Carrinho Freado na Areia *)

(* Dados *)
g = 9.8;
h = 5.0;
t = 1.25;

(* Calculo *)
vA = Sqrt[2 g h];
mu = vA/(g t);

(* Resultado *)
Print["vA = ", N[vA, 3], " m/s"];
Print["mu = ", N[mu, 3]];
