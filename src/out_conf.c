void Output_Conf() {

    double phimax;
    int nmax = 0;
    FILE  *fp1;
    char  fname1[100];

    sprintf(fname1,"prof.%08d", count);
    fp1  = fopen(fname1,"w");

    for (i = 0; i < nx; i++){
        for (j = 0; j < ny; j++){
         phimax=0.0;
          for (k = 0; k < np; k++){
              if (phi_old[k + (j + i * ny) * np] > phimax) {
               phimax = phi_old[k + (j + i * ny) * np];
               nmax = k;
              }
          }   

            fprintf(fp1,"%d\t%d\t%d\t%d\t%lf\n",i, j, act_grns[j + i * ny], nmax, phi_old[nmax + (j + i * ny) * np]);

        }
        fprintf(fp1,"\n");
    }

    fclose(fp1);
}
