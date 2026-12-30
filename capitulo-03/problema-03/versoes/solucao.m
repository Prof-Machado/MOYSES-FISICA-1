%% Dados
a = 3.0; b = 2.0;
theta_deg = 0:30:180;

%% Cálculo
theta = deg2rad(theta_deg);
s = sqrt(a^2 + b^2 + 2*a*b*cos(theta));

%% Resultado
for k = 1:numel(theta_deg)
    fprintf('theta = %5.1f graus: |a+b| = %.3f (entre %.1f e %.1f)\n', ...
        theta_deg(k), s(k), abs(a-b), a+b);
end
