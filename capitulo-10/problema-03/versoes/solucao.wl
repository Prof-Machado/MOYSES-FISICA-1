(* Problema 10.3 - Energia na Órbita Circular *)

(* Dados *)
GM = 4*10^14;
m = 1.0;
raios = {7*10^6, 2.8*10^7};

(* Cálculo e Resultado *)
Do[
  v = Sqrt[GM/r];
  U = -GM*m/r;
  E = 0.5*m*v^2 + U;
  Print["r = ", ScientificForm[N[r], 2], ": E/U = ", N[E/U, 3],
        "; v*sqrt(r) = ", ScientificForm[N[v*Sqrt[r]], 4]],
  {r, raios}
];
