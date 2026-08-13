print('='*30)
name='INVOICE'
res=name.center(31)
print(res)
invoice_no=7
print(f'Invoice No : INV {str(invoice_no).zfill(5)}'.center(31))
customer="john dae"
print(f'Customer : {customer.title()}'.center(33))
amount=199.99
print(f'Amount : ${amount}'.center(34))
print('='*30)

print('='*30)
a='CASH RECEIPT'; b='Receipt No: RCP-00045'; \
    c='Date: 10-Nov-2025'; d='Cashier: Alice Smith'
print(a.center(25),b.center(27),c.center(23),d.center(25),sep="\n")
print('='*30)

print('*'*30)
e='MOVIE TICKET'; f='TICKET: TKT-12007'; \
    g='MOVIE: Inception'; h='Seat: F-12'; i='Time: 07:30 PM'
print(e.center(26),f.center(26),g.center(24),h.center(17),i.center(21),sep="\n")
print('*'*30)

#note completed