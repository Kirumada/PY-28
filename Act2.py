file_read=open('Codingal.txt','r')
print('file in read mode')
print(file_read.read())
file_read.close()

file_write=open('Codingal.txt','w')
file_write.write('File in write mode ...')
file_write.write('HI! I am penguin. Iam 1 yr old')
file_write.close()

file_append=open('Codingal.txt','a')
file_append.write('\nFile in append mode ...')
file_append.write('\nHello! I am penguin. I am 1 yrs old')
file_append.close()