void Evolve ()
{

 void Output_Conf ();

 double *df;
 int *is, *number;

 int index, nph, Lrange, Mrange, LMrange, isl, ism;
 double psum, pl0, pl1, pl2, pl3, pl4, plsum, pm0, pm1, pm2, pm3, pm4, pmsum;
 double phixxm, phiyym, plkk, plk, phi_sum;
 int ll, mm, m, e, w, n, s;

 is = (int*)malloc(sizeof(int) * np * np);
 number = (int*)malloc(sizeof(int) * np);
 df = (double*)malloc(sizeof(double) * np);
       for (count = 0; count <= num_steps; count++) {
        if (count > 0) {
        for (i = 0; i < nx; i++) {
         for (j = 0; j < ny; j++) {
          if (act_grns[j + i * ny] > 1) {
          for (k = 0; k < np; k++) {
            phi_old[k + (j + i * ny) * np] = phi_new[k + (j + i * ny) * np];  
           }
           }
          }
         }
         }

        for (i = 0; i < nx; i++) {
         e = i + 1;
         w = i - 1;
         if (flag == 3) {
          if (i == nx - 1) e = 0;
          if (i == 0) w = nx - 1;
         }
         else {
          if (i == nx - 1) e = nx - 2;
          if (i == 0) w = 1;
         }

         for (j = 0; j < ny; j++) {
          n = j + 1;
          s = j - 1;
          if (flag == 3) {
           if (j == ny - 1) n = 0;
           if (j == 0) s = ny - 1;
          }
          else {
           if (j == ny - 1) n = ny - 2;
           if (j == 0) s = 1;
          }

          index = 0;
          for (k = 0; k < np; k++) {
           number[k] = 0;
           df[k] = 0.0;
          }
          for (k = 0; k < np; k++) {
           psum = phi_old[k + (j + e * ny) * np] +  phi_old[k + (n + i * ny) * np] +  
                  phi_old[k + (j + w * ny) * np] +  phi_old[k + (s + i * ny) * np];
           if (psum >= pss) {
            index += 1;
            number[index - 1] = k;
           }
          }
          nph = 0;
          if (index > 1) {
           for (ll = 0; ll < index; ll++) {
            l = number[ll];
            pl0 = phi_old[l + (j + i * ny) * np];
            pl1 = phi_old[l + (j + e * ny) * np];
            pl2 = phi_old[l + (j + w * ny) * np];
            pl3 = phi_old[l + (n + i * ny) * np];
            pl4 = phi_old[l + (s + i * ny) * np];
            plsum = pl0 + pl1 + pl2 + pl3 + pl4;
            isl = 0;
            Lrange = 0;
            if (plsum >= pss) {
             nph += 1;
             isl = 1;
             if (plsum <= (5.0 - pss)) Lrange = 1;
            }
            for (mm = 0; mm < index; mm++) {
             m = number[mm];
             pm0 = phi_old[m + (j + i * ny) * np];
             pm1 = phi_old[m + (j + e * ny) * np];
             pm2 = phi_old[m + (j + w * ny) * np];
             pm3 = phi_old[m + (n + i * ny) * np];
             pm4 = phi_old[m + (s + i * ny) * np];
             pmsum = pm0 + pm1 + pm2 + pm3 + pm4;
             ism = 0;
             Mrange = 0;
             if (pmsum >= pss) {
              ism = 1;
              if (pmsum <= (5.0 - pss)) Mrange = 1;
             }   
             is[m + l * np] = ism * isl;
             LMrange = Lrange * Mrange;
             if ((LMrange == 1) && (m != l)) {
              phixxm = (pm1 - 2.0 * pm0 + pm2) / (del_x * del_x); 
              phiyym = (pm3 - 2.0 * pm0 + pm4) / (del_y * del_y);
              if (flag == 1) df[l] += 0.5 * ce[l][m] * ce[l][m] * (phixxm + phiyym) + ww[l][m] * pm0; 
              else df[l] += 0.5 * cep * cep * (phixxm + phiyym) + www * pm0; 
             }
            }
           }
          
           for (ll = 0; ll < index; ll++) {
            l = number[ll];
            plkk = 0.0;
            for (mm = 0; mm < index; mm++) {
             m = number[mm];
             if (m != l) plkk += (double) is[m + l * np] * emm * (df[l] - df[m]);
            }
            plk = -2.0 * plkk / (double) nph;
            phi_new[l + (j + i * ny) * np] = phi_old[l + (j + i * ny) * np] + del_t * plk; 
            if (phi_new[l + (j + i * ny) * np] < 0.0)  phi_new[l + (j + i * ny) * np] = 0.0; 
            if (phi_new[l + (j + i * ny) * np] > 1.0)  phi_new[l + (j + i * ny) * np] = 1.0; 
           }
          }

         phi_sum = 0.0;
          for (k = 0; k < np; k++) phi_sum += phi_new[k + (j + i * ny) * np];
          for (k = 0; k < np; k++) phi_new[k + (j + i * ny) * np] =  phi_new[k + (j + i * ny) * np] / phi_sum;
           
          act_grns[j + i * ny] = index;
         }
        }
        if (((count % op_steps) == 0) || (count == num_steps)) {
         end = clock();
         cpu_time = ((double) (end - start)) / CLOCKS_PER_SEC;
         Output_Conf();
         printf ("step %8d  simulation_time=%le  CPU_time=%lf  -> prof.%08d\n", count, sim_time, cpu_time, count);
        }
        sim_time += del_t;
       }
 free(is);
 free(number);
 free(df);

}
#include "out_conf.c"

