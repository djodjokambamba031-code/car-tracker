section.text
global _start

_start:
    mov eax,10
    mov ebx, 5
    add eax, ebx


    mov eax,60
    mov edi,0
    syscall