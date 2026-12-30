(* Problema 5.4 -- Bolinhas de Isopor Carregadas *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
m = 0.5*^-3; (* massa de cada bolinha (kg) *)
g = 9.8; (* aceleracao da gravidade (m/s^2) *)
l = 0.30; (* comprimento do fio (m) *)
k = 8.988*^9; (* constante de Coulomb *)
theta = 30 Degree; (* semi-angulo de abertura dos fios *)

(* Calculo *)
(* Separacao entre as bolinhas e forca eletrica de equilibrio *)
r = N[2*l*Sin[theta]];
f = N[m*g*Tan[theta]];

(* F = k q^2 / r^2  =>  q = r Sqrt[F/k] *)
q = r*Sqrt[f/k];

(* Resultado *)
Print["r = ", NumberForm[r, {2, 2}], " m"];
Print["F = ", ScientificForm[f, 3], " N"];
Print["q = ", ScientificForm[q, 2], " C"];
