%% Dados
g = 9.8; v0 = 10.0; xs = 6.0; ys = 2.0;

%% Cálculo
Am = v0^2/g;
y_parabola = 0.5*(Am - xs^2/Am);
k = xs^2/(2*Am);
T = roots([k, -xs, ys + k]);
angulos = rad2deg(atan(T));

%% Resultado
fprintf('ponto (%.1f, %.1f) abaixo da parabola (%.2f m): angulos %s\n', ...
    xs, ys, y_parabola, mat2str(round(angulos, 2)));
