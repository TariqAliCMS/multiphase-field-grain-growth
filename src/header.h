#include<stdio.h>
#include<stddef.h>
#include<stdlib.h>
#include<math.h>
#include <time.h>
#define PI acos(-1.0) 

int i, j, k, l;

clock_t start, end;
double cpu_time;

long SEED;
double *phi_old, *phi_new;
int *act_grns;

int num_steps, count, op_steps;

int flag;

double del_x, del_y, del_t;

double sim_time, total_time;

int nx, ny, np;

FILE *fpout;

double emob, sigma, delta, tifac;
double pss, www, cep, emm;

double ww[3][3], ce[3][3];
double sigma12, sigma13, sigma23;

int rad;
