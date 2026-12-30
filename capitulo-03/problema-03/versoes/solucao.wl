(* Dados *)
a = 3.0; b = 2.0;
thetaDeg = Range[0, 180, 30];

(* Cálculo *)
s[thDeg_] := Sqrt[a^2 + b^2 + 2 a b Cos[thDeg Degree]];

(* Resultado *)
Do[
  Print["theta = ", N[th, 3], " graus: |a+b| = ", N[s[th], 4],
        " (entre ", N[Abs[a - b], 2], " e ", N[a + b, 2], ")"],
  {th, thetaDeg}
]
