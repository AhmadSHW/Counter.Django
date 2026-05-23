from django.shortcuts import render, redirect


def index(request):
	#check if the session is avalibale:
	if 'count' in request.session:
		request.session['count'] += 1
	else:
		request.session['count'] = 1    # the first increase


	if 'visits' in request.session:
		request.session['visits'] += 1
	else:
		request.session['visits'] = 1


	return render(request, "index.html", {
		'count': request.session['count'],
		'visits': request.session['visits'],
	})


def destroy_session(request):
	del request.session['count'] # clear the session
	return redirect('/')  # return the root


def add_two(request):
	request.session['count'] += 2
	return redirect('/')


