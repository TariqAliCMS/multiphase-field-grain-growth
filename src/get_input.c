void
Get_Input_Spino (char *fnin, char *fnout)
{
 FILE *fpin, *fpcout;
 char  param[100];

 if (!(fpcout = fopen (fnout, "w"))) {
  printf ("File:%s could not be opened \n", fnout);
  exit (1);
 }
 fprintf (fpcout, "The name of this file is : %s \n", fnout);
 fprintf (fpcout, "Input is from            : %s \n", fnin);

 if (!(fpin = fopen (fnin, "r"))) {
  printf ("File: %s could not be opened \n", fnin);
  exit (1);
 }

 if(fscanf (fpin, "%s%d", param,&nx));
 if(fscanf (fpin, "%s%d", param,&ny));
 if(fscanf (fpin, "%s%d", param,&np));
 if(fscanf (fpin, "%s%lf",param,&del_x));
 if(fscanf (fpin, "%s%lf",param,&del_y));
 if(fscanf (fpin, "%s%ld",param,&SEED));
 if(fscanf (fpin, "%s%d", param,&op_steps));
 if(fscanf (fpin, "%s%d", param,&num_steps));
 if(fscanf (fpin, "%s%lf",param,&emob));
 if(fscanf (fpin, "%s%lf",param,&tifac));
 if(fscanf (fpin, "%s%lf",param,&sigma));
 if(fscanf (fpin, "%s%lf",param,&sigma12));
 if(fscanf (fpin, "%s%lf",param,&sigma13));
 if(fscanf (fpin, "%s%lf",param,&sigma23));
 if(fscanf (fpin, "%s%lf",param,&delta));
 if(fscanf (fpin, "%s%d", param,&rad));
 if(fscanf (fpin, "%s%d", param,&flag));
 fclose (fpin);

 printf ("nx = %d\n", nx);
 printf ("ny = %d\n", ny);
 printf ("np = %d\n", np);
 printf ("del_x = %lf\n", del_x);
 printf ("del_y = %lf\n", del_y);
 printf ("Seed = %ld\n", SEED);
 printf ("Output frequency = %d\n", op_steps);
 printf ("num_steps = %d\n", num_steps);
 printf ("GB mobility=%lf\n", emob);
 printf ("Time factor=%lf\n", tifac);
 printf ("GB energy=%lf\n", sigma);
 printf ("GB energy(12)=%lf\n", sigma12);
 printf ("GB energy(13)=%lf\n", sigma13);
 printf ("GB energy(23)=%lf\n", sigma23);
 printf ("GB width=%lf\n", delta);
 printf ("Grain radius=%d\n", rad);
 printf ("flag = %d\n", flag);

 fprintf (fpcout, "nx = %d\n", nx);
 fprintf (fpcout, "ny = %d\n", ny);
 fprintf (fpcout, "np = %d\n", np);
 fprintf (fpcout, "del_x = %lf\n", del_x);
 fprintf (fpcout, "del_y = %lf\n", del_y);
 fprintf (fpcout, "Seed = %ld\n", SEED);
 fprintf (fpcout, "Output frequency = %d\n", op_steps);
 fprintf (fpcout, "num_steps = %d\n", num_steps);
 fprintf (fpcout, "GB mobility=%lf\n", emob);
 fprintf (fpcout, "Time factor=%lf\n", tifac);
 fprintf (fpcout, "GB energy=%lf\n", sigma);
 fprintf (fpcout, "GB energy(12)=%lf\n", sigma12);
 fprintf (fpcout, "GB energy(13)=%lf\n", sigma13);
 fprintf (fpcout, "GB energy(23)=%lf\n", sigma23);
 fprintf (fpcout, "GB width=%lf\n", delta);
 fprintf (fpcout, "Grain radius=%d\n", rad);
 fprintf (fpcout, "flag = %d\n", flag);
 fclose (fpcout);
}
