program main

implicit none

integer::a(29),b,i,j

b=0

do i=1,29

a(i)=i*2

end do

do j=1,29

print*,a(j)

b=b+1

if(b==5)then

print*

b=0

end if

end do

end program 