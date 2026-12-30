(* Problema 1.8 - Materia no universo *)

(* Dados *)
r = 1*^26;       (* m, raio do universo observavel *)
mH = 1.67*^-27;  (* kg, massa do atomo de hidrogenio *)
rNucleo = 1.2*^-15;  (* m, raio de um nucleon *)

(* Calculo *)
v = 4/3 * Pi * r^3;
m = 3 * mH * v;                      (* (a) massa total *)
nNucleons = 3 * v;                    (* (b) numero de nucleons *)
rhoU = 3 * mH;                        (* kg/m^3, densidade media do universo *)
rhoN = mH / (4/3 * Pi * rNucleo^3);   (* kg/m^3, densidade nuclear *)

(* Resultado *)
Print["(a) M = ", ScientificForm[N[m], 2], " kg"];
Print["(b) N = ", ScientificForm[N[nNucleons], 2], " nucleons"];
Print["(c) rho_U = ", ScientificForm[N[rhoU], 2], " kg/m^3, rho_nuc = ",
  ScientificForm[N[rhoN], 2], " kg/m^3, razao = ", ScientificForm[N[rhoU/rhoN], 1]];
