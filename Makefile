.PHONY: build
build:
	cd libPython && python3 setup.py build_ext --inplace
	# compile the RooFit macros now, so that parallel jobs (runSF.py) do not do it at the same time
	python3 -c "import libPython.fitUtils"

.PHONY: clean
clean:
	rm -f -r libPython/build/
	rm -f libPython/histUtils*.so libPython/histUtils.cpp
	rm -f libCpp/*_C.so libCpp/*_cc.so libCpp/*.d libCpp/*.pcm
