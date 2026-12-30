(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.14 *)
(* Bloquinho Sobre A Prancha *)

(* Dados *)
g = 9.8; m = 0.1; M = 0.5; L = 2.0;

(* Cálculo *)
fmax = (M + m)*0.4*g;          (* força máxima sem deslizamento relativo *)
ab = 0.35*g;                   (* aceleração do bloquinho (atrito cinético) *)
ap = (3 - 0.35*m*g)/M;         (* aceleração da prancha com F = 3 N *)
t = Sqrt[2*L/(ap - ab)];       (* tempo para o bloquinho cair da prancha *)

(* Resultado *)
Print["Fmax = ", N[fmax, 4], " N"];
Print["ab   = ", N[ab, 3], " m/s^2"];
Print["ap   = ", N[ap, 3], " m/s^2"];
Print["t    = ", N[t, 3], " s"];
