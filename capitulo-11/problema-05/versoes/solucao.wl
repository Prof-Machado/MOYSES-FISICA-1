(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.5 · O Átomo De Bohr *)

(* Dados *)
k = 8.99*10^9; e = 1.60*10^-19; m = 9.11*10^-31; hb = 1.05*10^-34; c = 3.0*10^8;

(* Cálculo *)
r1 = hb^2 / (m*k*e^2);
E1 = -k*e^2 / (2*r1) / e;
v1 = k*e^2 / hb;

(* Resultado *)
Print["r1 = ", ScientificForm[r1, 3], " m; E1 = ", N[E1, 4], " eV; v1/c = ",
  ScientificForm[v1/c, 3], " = 1/", Round[c/v1]];

Print["nível n | r_n (Å) | E_n (eV)"];
Do[
  Print[n, " | ", N[n^2*r1*10^10, 3], " | ", N[E1/n^2, 4]],
  {n, 1, 4}
];
