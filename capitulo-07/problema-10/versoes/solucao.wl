(* Moysés Nussenzveig, Física Básica 1 (4a ed.) - Problema 7.10 *)
(* Bolinhas no Triângulo *)

(* Dados *)
m = 0.1; g = 9.8; k = 20.0; l0 = 0.3;

(* Potencial em função do comprimento l *)
U[l_] := 0.5*k*(l - l0)^2 - Sqrt[3]*m*g*l;

(* Pontos notáveis *)
lEq = l0 + Sqrt[3]*m*g/k;
lMax = l0 + 2*Sqrt[3]*m*g/k;

(* Resultado *)
Print["l_eq = ", N[lEq, 5], " m"];
Print["U(l0) = ", N[U[l0], 5], " J, U(l_max) = ", N[U[lMax], 5], " J (devem ser iguais)"];
Print["(c) faixa de oscilação: ", l0, " m <= l <= ", N[lMax, 5], " m"];
Print["(d) oscilação harmônica simples em torno de l_eq"];
