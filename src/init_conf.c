void Init_Conf(){

 double r[9], rmin, *centx, *centy;
 int nmin = 0;
 srand(SEED);

 double angle, p0sum, xi, yi;

 centx = (double*)malloc(sizeof(double) * np);
 centy = (double*)malloc(sizeof(double) * np);
 for (k=0; k < np; k ++) {
  centx[k] = (double) (rand() % nx);
  centy[k] = (double) (rand() % ny);
 }

        for (i = 0; i < nx; i++) {
         for (j = 0; j < ny; j++) {
          for (k = 0; k < np; k++) {
            phi_old[k + (j + i * ny) * np] = 0.0;
            phi_new[k + (j + i * ny) * np] = 0.0;
          }
         }
       }

 if (flag == 1) {

  double aa[np], amin[np];

        for (k = 0; k < np-1; k++) aa[k] = 360.0/(double)np; 
        aa[np-1] = 0.0;
        amin[0] = 0.0;

        for (k = 0; k < np-1; k++) { 
         aa[k+1] = aa[k+1] + aa[k];
         amin[k+1] = aa[k];
        }

        for (i = 0; i < nx; i++) {
         for (j = 0; j < ny; j++) {
      
          xi = (double) (i-nx/2); 
          yi = (double) (j-ny/2); 
  
          angle = acos(xi/(sqrt(xi*xi+yi*yi))) * 180.0 /PI;
          if (yi < 1.0e-8) angle = 360.0 - angle;

          for (k = 0; k < np-1; k++)  if ((angle >= amin[k]) && (angle < aa[k])) phi_new[k + (j + i * ny) * np] = 1.0;
          p0sum = 0.0;
          for (k = 0; k < np-1; k++) p0sum += phi_new[k + (j + i * ny) * np];
          if (p0sum < pss) phi_new[np - 1 + (j + i * ny) * np] = 1.0; 

         }
       }
 }

 if (flag == 2) {

  double aa[np-1], amin[np-1];

        for (k = 0; k < np-2; k++) aa[k] = 360.0/(double)(np-1); 
        aa[np-2] = 0.0;
        amin[0] = 0.0;

        for (k = 0; k < np-2; k++) { 
         aa[k+1] = aa[k+1] + aa[k];
         amin[k+1] = aa[k];
        }

        for (i = 0; i < nx; i++) {
         for (j = 0; j < ny; j++) {
      
          xi = (double) (i-nx/2); 
          yi = (double) (j-ny/2); 
  
          angle = acos(xi/(sqrt(xi*xi+yi*yi))) * 180.0 /PI;
          if (yi < 1.0e-8) angle = 360.0 - angle;

          for (k = 0; k < np-2; k++)  if ((angle >= amin[k]) && (angle < aa[k])) phi_new[k + (j + i * ny) * np] = 1.0;
          p0sum = 0.0;
          for (k = 0; k < np-2; k++) p0sum += phi_new[k + (j + i * ny) * np];
          if (p0sum < pss) phi_new[np - 2 + (j + i * ny) * np] = 1.0; 

          if ((i - nx/2)*(i - nx/2) + (j - ny/2)*(j - ny/2) <= rad*rad) {
           phi_new[np - 1 + (j + i * ny) * np] = 1.0;
           for (k = 0; k < np-1; k++) phi_new[k + (j + i * ny) * np] = 0.0;
          }

         }
       }
 }

 if (flag == 3) {
  for (i = 0; i < nx; i++) {
  for (j = 0; j < ny; j++) {
   rmin = (double) (nx * nx + ny * ny);
   for (k=0; k < np; k ++) {
    r[0] = (centx[k] - (double) i) * (centx[k] - (double) i) +  (centy[k] - (double) j) *  (centy[k] - (double) j);
    r[1] = (centx[k] - (double) i) * (centx[k] - (double) i) +  (centy[k] - (double) (j + ny)) *  (centy[k] - (double) (j + ny));
    r[2] = (centx[k] - (double) i) * (centx[k] - (double) i) +  (centy[k] - (double) (j - ny)) *  (centy[k] - (double) (j - ny));
    r[3] = (centx[k] - (double) (i + nx)) * (centx[k] - (double) (i + nx)) +  (centy[k] - (double) j) *         (centy[k] - (double) j);
    r[4] = (centx[k] - (double) (i + nx)) * (centx[k] - (double) (i + nx)) +  (centy[k] - (double) (j + ny)) *  (centy[k] - (double) (j + ny));
    r[5] = (centx[k] - (double) (i + nx)) * (centx[k] - (double) (i + nx)) +  (centy[k] - (double) (j - ny)) *  (centy[k] - (double) (j - ny));
    r[6] = (centx[k] - (double) (i - nx)) * (centx[k] - (double) (i - nx)) +  (centy[k] - (double) j) *         (centy[k] - (double) j);
    r[7] = (centx[k] - (double) (i - nx)) * (centx[k] - (double) (i - nx)) +  (centy[k] - (double) (j + ny)) *  (centy[k] - (double) (j + ny));
    r[8] = (centx[k] - (double) (i - nx)) * (centx[k] - (double) (i - nx)) +  (centy[k] - (double) (j - ny)) *  (centy[k] - (double) (j - ny));
    for (l = 0; l < 9; l ++) {
     if (r[l] < rmin) {
      rmin = r [l];
      nmin = k;
     }
    }
   }
   phi_new[nmin + (j + i * ny) * np] = 1.0;
  }
  }
 }

        for (i = 0; i < nx; i++) 
         for (j = 0; j < ny; j++) 
          for (k = 0; k < np; k++) 
            phi_old[k + (j + i * ny) * np] = phi_new[k + (j + i * ny) * np];

 free(centx);
 free(centy);
 
}
