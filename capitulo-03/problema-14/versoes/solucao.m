%% Dados
g = 9.8; v0 = 15.0; X = 15.0; Y = 1.8;

%% Cálculo e Resultado
k = g*X^2/(2*v0^2);
Ts = sort(roots([k, -X, Y + k]));
for T = Ts.'
    th = atan(T);
    vx = v0*cos(th);
    tempo_ate_x = X/vx;
    vy = v0*sin(th) - g*tempo_ate_x;
    tau = max(real(roots([-g/2, vy, Y])));
    dv = 5.5/tau - vx;
    fprintf('theta = %.1f graus: vx = %.2f, vy = %.2f, tau = %.3f s, dv min = %.2f m/s\n', ...
        rad2deg(th), vx, vy, tau, dv);
end
