(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.7 · Órbitas Pelo Potencial Efetivo *)

(* Dados *)
GMm = 1.0; l2m = 1.0; (* GMm = 1, l^2/m = 1 (m = 1) *)
E = -0.3;

(* Cálculo *)
(* V_ef(r) == E  =>  E r^2 + GMm r - l2m/2 == 0 *)
raizes = Sort[r /. NSolve[E*r^2 + GMm*r - l2m/2 == 0, r, Reals]];
{rp, ra} = raizes;
a = (rp + ra)/2;
exc = Sqrt[1 + l2m/(2 a^2 E)];

(* Resultado *)
Print["r0 = 1, E0 = -0,5; E = ", E, ": rp = ", N[rp, 5], ", ra = ", N[ra, 5],
  ", a = ", N[a, 5], " (-GMm/2E = ", N[-GMm/(2 E), 5], "); e = ", N[exc, 5],
  " = (ra-rp)/(ra+rp) = ", N[(ra - rp)/(ra + rp), 5]];
