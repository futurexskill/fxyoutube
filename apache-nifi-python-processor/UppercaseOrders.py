from nifiapi.flowfiletransform import FlowFileTransform, FlowFileTransformResult


class UppercaseOrders(FlowFileTransform):
    class Java:
        implements = ['org.apache.nifi.python.processor.FlowFileTransform']

    class ProcessorDetails:
        version = '0.0.1'
        description = 'Upper-cases the FlowFile content and adds the attribute python.processed = true.'
        tags = ['example', 'python', 'store orders']

    def __init__(self, **kwargs):
        pass

    def transform(self, context, flowfile):
        text = flowfile.getContentsAsBytes().decode('utf-8')
        return FlowFileTransformResult(relationship='success', contents=text.upper(),
                                       attributes={'python.processed': 'true'})
