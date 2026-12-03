#include"header.h"

int main (int argc, char *argv[])
{
 void Get_Input_Spino (char *fnin, char *fnout);
 void Init_Conf ();
 void Evolve ();
 
 /* Control file: names the input and echo-output parameter files.
    Default "MultiPhaseSolve"; can be given as the first argument. */
 char finput[256] = "MultiPhaseSolve";
 if (argc > 1) snprintf (finput, sizeof finput, "%s", argv[1]);

 char fnin[30], fnout[30];
 
 FILE *fp, *fgc;

 if (!(fp = fopen (finput, "r"))) {
  printf ("File:%s could not be opened\n", finput);
  exit (EXIT_FAILURE);
 }
  if(fscanf (fp, "%s", fnin)==1){
  printf("Filename: %s\n",fnin);
  }
  
  if(fscanf (fp, "%s", fnout)==1){
  printf("Filename: %s\n",fnout);
  }
 
if (!(fpout = fopen (fnout, "w"))) {
  printf ("File:%s could not be opened\n", fnout);
  exit (EXIT_FAILURE);
 }
  fclose (fp);
  fclose (fpout);

 Get_Input_Spino (fnin, fnout);
 if (flag == 1) np =3;

 phi_old = (double*)malloc(sizeof(double) * np * nx * ny);
 phi_new = (double*)malloc(sizeof(double) * np * nx * ny);
 act_grns = (int*)malloc(sizeof(int) * nx * ny);
 
  start = clock();

  pss = 0.0001; 
  delta = delta * del_x;   /* input delta is in grid cells */
  www = 2.0 * sigma / delta;
  cep = 4.0 * sqrt (delta * sigma) / PI;
  emm = emob * PI * PI / (16.0 * delta);

 if (flag == 2) {
  del_x = 1.0;
  del_y = 1.0;
  delta = 3.0 * del_x;
  sigma = 1.0;
  www = 2.0 * sigma / delta;
  cep = 4.0 * sqrt (delta * sigma) / PI;
  emm = 1.0;
  emob = emm * 16.0 * delta/(PI*PI);
 }

 if (flag == 1) {

        for (i = 0; i < 3; i++) {
         for (j = 0; j < 3; j++) {

          if (i + j == 1) {
           ww[i][j] = 2.0 * sigma12 / delta;
           ce[i][j] = 4.0 * sqrt (delta * sigma12) / PI;
          } 
          if (i + j == 2) {
           ww[i][j] = 2.0 * sigma13 / delta;
           ce[i][j] = 4.0 * sqrt (delta * sigma13) / PI; 
          } 
          if (i + j == 3) {
           ww[i][j] = 2.0 * sigma23 / delta;
           ce[i][j] = 4.0 * sqrt (delta * sigma23) / PI; 
          } 
          if (i == j) {
           ww[i][j] = 0.0;
           ce[i][j] = 0.0; 
          } 
         }
        }

        printf("Barrier heights:\n");
        for (i = 0; i < 3; i++) {
         for (j = 0; j < 3; j++) printf("%lf\t", ww[i][j]);         
         printf("\n");
        }

        printf("Gradient coefficients:\n");
        for (i = 0; i < 3; i++) {
         for (j = 0; j < 3; j++) printf("%lf\t", ce[i][j]);         
         printf("\n");
        }

        if (sigma12 >= sigma13) {
         sigma = sigma12;
         if (sigma23 >= sigma12) sigma = sigma23;
        }
        else {
         sigma = sigma13;
         if (sigma23 >= sigma13) sigma = sigma23;
        }
  
  printf("Maximum interfacial energy=%lf\n", sigma);

 }

  del_t = del_x * del_x / (4.0 * emob * sigma) * tifac;

  fgc = fopen("simulation_chara.dat", "w");
  printf("Time increament=%le\n", del_t);
  fprintf(fgc, "Time increament=%le\n", del_t);

  sim_time = 0.0; 
  count = 0;

  Init_Conf (); 
  Evolve ();

  end = clock();
  cpu_time = ((double) (end - start)) / CLOCKS_PER_SEC;

  printf ("simulation_time=%le\tCPU_time=%lf\n", sim_time, cpu_time); 
  fprintf (fgc, "simulation_time=%le\tCPU_time=%lf\n", sim_time, cpu_time); 
  fclose(fgc);
 
 free (phi_old);
 free (phi_new);
 free (act_grns);
 return (0);
}

#include "get_input.c"
#include "init_conf.c"
#include "evolve.c"

