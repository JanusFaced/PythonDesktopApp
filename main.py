from tkinter import *

def make_label(window, list_text, size_symbol, bg, x, y):

	text = list_text[0]
	textvariable = list_text[1]

	if ( text != None):
		label = Label(window, text=text, font=("Arial", size_symbol))
	
	elif ( textvariable != None ):
		label = Label(window, textvariable=textvariable, font=("Arial", size_symbol))
	
	if ( bg != None ): label.configure(bg=bg)
	
	label.place(x = x, y = y)

	return label

def make_entry(window, text, size_symbol, bg, x, y):
	
	entry = Entry(window, text=text, font=("Arial", size_symbol))
	
	if ( bg != None ): entry.configure(bg=bg)
	
	entry.place(x = x, y = y)

	return entry

def make_button(window, text, size_symbol, bg, x, y, function):
	
	button = Button(window, text=text, command=function, font=("Arial", size_symbol))
	
	if ( bg != None ): button.configure(bg=bg)
	
	button.place(x = x, y = y)

	return button

def adder_api():
	
	name_exchange = entry_exchange.get()
	api_key = entry_key.get()
	api_secret = entry_secret.get()

	current_text = str_report.get()
	current_text += '\n > Added: API ' + str(name_exchange) + ' key secret '
	str_report.set(current_text)

def start_trading():

	current_text = str_report.get()
	current_text += '\n > Start trading...'
	str_report.set(current_text)

window = Tk()

str_report = StringVar()
str_report.set('Work history:\n')

double_depo = DoubleVar()
double_depo.set(0.00)

depo = double_depo.get()

str_depo = StringVar()
str_depo.set('Depo: ' + str(depo) + '$')

window_w = 1000
window_h = 500

window_w_coord = 250
window_h_coord = 150

window.geometry(
					str(window_w)       + 'x' + str(window_h)
					+ '+' +
					str(window_w_coord) + '+' + str(window_h_coord)
				)

window.title("Мое первое окно")

label_icon_XY = [
					window_w*0.025,
					window_h*0.05
				]

label_depo_XY = [
					window_w*0.025,
					window_h*0.250
				]

LEB_EKS_XY = [
				window_w*0.22,
				window_w*0.35,
				window_w*0.60,
				window_h*0.07,
				window_h*0.14,
				window_h*0.21
			 ]

label_report_XY = [
					window_w*0.75,
					window_h*0.05
				  ]

button_start_trading_XY = [
							window_w*0.025,
							window_h*0.15
						  ]

label_icon = make_label(window, ["NeuroLineBot", None    ], 20, 'gray', label_icon_XY[0], label_icon_XY[1])
label_depo = make_label(window, [None          , str_depo], 20, None  , label_depo_XY[0], label_depo_XY[1])

label_exchange = make_label(window, ["Exchange: ", None], 16, None, LEB_EKS_XY[0], LEB_EKS_XY[3])
label_key      = make_label(window, ["Key: "     , None], 16, None, LEB_EKS_XY[0], LEB_EKS_XY[4])
label_secret   = make_label(window, ["Secret: "  , None], 16, None, LEB_EKS_XY[0], LEB_EKS_XY[5])
entry_exchange = make_entry(window, ''                  , 16, None, LEB_EKS_XY[1], LEB_EKS_XY[3])
entry_key      = make_entry(window, ''                  , 16, None, LEB_EKS_XY[1], LEB_EKS_XY[4])
entry_secret   = make_entry(window, ''                  , 16, None, LEB_EKS_XY[1], LEB_EKS_XY[5])

button_exchange_key_secret = make_button(window, "Confirm", 10, None, LEB_EKS_XY[2], LEB_EKS_XY[4], adder_api)

label_report = make_label(window, [None, str_report], 10, 'gray', label_report_XY[0], label_report_XY[1])

button_start_trading = make_button(
									window,
									"Start Trading!",
									16,
									None,
									button_start_trading_XY[0],
									button_start_trading_XY[1],
									start_trading
								   )

window.mainloop()
