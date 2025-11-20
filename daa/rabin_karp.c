#include <stdio.h>
#include <string.h>
#include <stdbool.h>
int computehash(char* s,unsigned long n){
	int sum=0;
	for(int i=0;i<n;i++){
		sum += (s[i]-'a'+1);
	}
	return sum%13;
}
int isequal(char*a,char* b,unsigned int n){
	for(int i=0;i<n;i++,a++,b++){
		if(*a != *b) return false;
	}
	return true;
}
int rabin_karp(char* str,char* pattern){
	unsigned int n=strlen(str);
	unsigned int m=strlen(pattern);
	int hasharr[n-m+1];
	hasharr[0]=computehash(str,m);
	for(int i=1;i<n-m+1;i++){
		hasharr[i]=(hasharr[i-1]-str[i-1]+str[i+m-1])%13;
	}
	printf("hasharr: ");
	for(int j=0;j<n-m+1;j++){
		printf("%d ",hasharr[j]);
	}
	printf("\n");
	int patternhash=computehash(pattern,m);
	printf("Hash of pattern= %d\n",patternhash);
	for(int i=0;i<n-m+1;i++){
		if((hasharr[i]==patternhash) && isequal(pattern,str+i,m)){
			return i;
		}
	}
	return -1;
}
int main(){
	char* string="abcdddfdfhrkrurbfkdexx";
	char* pattern="exx";
	int result=rabin_karp(string,pattern);
	if(result == -1){
		printf("no match found\n");
	}else {
		printf("pattern found at index %d\n",result);
	}
	return 0;
}
