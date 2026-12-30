(* Dados *)
g = 9.8; v0 = 20.0;

(* Cálculo *)
Am = v0^2/g;
Alist = {0.5 Am, 0.9 Am};

(* Resultado *)
Do[
  dl = 0.5 ArcCos[A/Am];
  r1 = Am Sin[2 (Pi/4 + dl)];
  r2 = Am Sin[2 (Pi/4 - dl)];
  Print["A = ", N[A, 4], " m: delta = ", N[dl*180/Pi, 4], " graus -> alcances ", N[r1, 4], " e ", N[r2, 4], " m"],
  {A, Alist}
]
