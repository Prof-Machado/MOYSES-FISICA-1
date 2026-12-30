(* Problema 1.10 - O ultimo suspiro de Julio Cesar *)

(* Dados *)
na = 6.02*^23;     (* 1/mol, Avogadro *)
vMolar = 22.4;      (* L/mol, volume molar nas CNTP *)
vSuspiro = 0.5;     (* L, volume de um suspiro *)
mAtm = 5.1*^21;     (* g, massa da atmosfera *)
mMolar = 29;        (* g/mol, massa molar do ar *)

(* Calculo *)
n = vSuspiro / vMolar * na;   (* moleculas por suspiro *)
nAtm = mAtm / mMolar * na;     (* moleculas na atmosfera *)
k = n^2 / nAtm;

(* Resultado *)
Print["n = ", ScientificForm[N[n], 2], " moleculas por suspiro"];
Print["N = ", ScientificForm[N[nAtm], 2], " moleculas na atmosfera"];
Print["<k> = ", N[k, 2], "  ->  P(pelo menos 1) = ", N[1 - Exp[-k], 2]];
